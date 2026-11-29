"""启动本地 Logo 评审服务，或用 CLI 接续本地和托管设计任务。"""

import argparse
import fcntl
import hashlib
import json
import os
import tempfile
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

from build_review import load_manifest
from hosted_workstation import run_hosted
from workstation import JOB_ROUTE, PAGE, STEPS, MissingTask, Workstation


STAGES = ("shape", "color", "final")
UI = Path(__file__).with_suffix(".html")


class Review:
    """管理一个设计任务、候选清单和可追溯的选择。"""

    def __init__(self, state, shape, color, title):
        self.path = state
        self.title = title
        self.manifests = {"shape": shape, "color": color}
        self.lock = Lock()
        self.state = json.loads(state.read_text()) if state.exists() else {
            "revision": 0, "decisions": {}, "events": [],
        }

    def candidates(self):
        options = {}
        errors = {}
        for stage, manifest in self.manifests.items():
            options[stage] = []
            if manifest is None or not manifest.exists():
                continue
            try:
                projects = load_manifest(manifest)["projects"]
                for item in projects:
                    light = item["assets"]["asset"]
                    dark = item["assets"]["darkAsset"] or light
                    evidence = light["sha256"] + dark["sha256"]
                    options[stage].append({
                        "id": item["id"], "name": item["name"],
                        "sha": hashlib.sha256(evidence.encode()).hexdigest(),
                        "light": light["dataUri"], "dark": dark["dataUri"],
                        "rationale": " ".join(item["rationale"]),
                    })
            except (KeyError, ValueError, OSError) as exc:
                errors[stage] = "候选清单暂不可读。检查 manifest 和素材后刷新。"
                print(f"{stage}: {exc}", flush=True)
        return options, errors

    def record(self, payload, decision=False):
        stage = payload.get("stage")
        if stage not in STAGES:
            raise ValueError("未知评审阶段。")
        message = payload.get("message", "")
        if not isinstance(message, str) or len(message) > 500:
            raise ValueError("记录需要在 500 字以内。")
        event = {
            "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "kind": "decision" if decision else "note", "stage": stage,
            "message": message.strip(),
        }
        with self.lock:
            state = self.state
            choices = dict(state["decisions"])
            if decision:
                if payload.get("revision") != state["revision"]:
                    raise ValueError("进度已变化。刷新页面后再确认。")
                options, _ = self.candidates()
                previous = {step: next((item for item in options[step]
                                        if item["id"] == choices.get(step, {}).get("id")
                                        and item["sha"] == choices.get(step, {}).get("sha")), None)
                            for step in ("shape", "color")}
                if stage in ("color", "final") and previous["shape"] is None:
                    raise ValueError("先确认当前版本的形态。")
                if stage == "final":
                    selected = previous["color"]
                else:
                    selected = next((item for item in options[stage]
                                     if item["id"] == payload.get("candidate")
                                     and item["sha"] == payload.get("sha")), None)
                if selected is None:
                    raise ValueError("候选素材已更新。刷新评审后再确认。")
                if stage == "final" and not all(
                    selected[tone].startswith("data:image/svg+xml;") for tone in ("light", "dark")
                ):
                    raise ValueError("请先提供浅底和深底所用的 SVG，再确认定稿。")
                choice = {key: selected[key] for key in ("id", "name", "sha")}
                if choices.get(stage) != choice:
                    for downstream in STAGES[STAGES.index(stage) + 1:]:
                        choices.pop(downstream, None)
                choices[stage] = choice
                event["choice"] = choice
            elif not event["message"]:
                raise ValueError("填写要记录的进度。")
            new_state = {
                "revision": state["revision"] + 1, "decisions": choices,
                "events": [*state["events"], event],
            }
            with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=self.path.parent,
                                             prefix=".logo-review-", delete=False) as handle:
                pending = Path(handle.name)
                try:
                    json.dump(new_state, handle, ensure_ascii=False, indent=2)
                    handle.flush()
                    os.fsync(handle.fileno())
                    os.replace(pending, self.path)
                finally:
                    pending.unlink(missing_ok=True)
            self.state = new_state


class Handler(BaseHTTPRequestHandler):
    """只开放同源页面、评审候选和两种记录入口。"""

    def send(self, body, code=200, mime="application/json"):
        if isinstance(body, dict):
            body = json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", f"{mime}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'none'; img-src data:; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(body)

    def valid_host(self):
        return self.headers.get("Host") == f"127.0.0.1:{self.server.server_port}"

    def do_GET(self):
        if not self.valid_host():
            return self.send({"error": "请使用服务显示的本机地址。"}, 403)
        if hasattr(self.server, "workstation"):
            return self.get_job()
        review = self.server.review
        if self.path == "/":
            return self.send(UI.read_bytes(), mime="text/html")
        if self.path == "/api/state":
            return self.send({"title": review.title, **review.state})
        if self.path == "/api/options":
            options, errors = review.candidates()
            return self.send({"options": options, "errors": errors})
        self.send({"error": "页面不存在。"}, 404)

    def do_POST(self):
        origin = self.headers.get("Origin")
        if not self.valid_host() or (origin and origin != f"http://{self.headers['Host']}"):
            return self.send({"error": "只接受本机同源请求。"}, 403)
        if hasattr(self.server, "workstation"):
            return self.post_job(origin)
        if self.path not in ("/api/note", "/api/decisions"):
            return self.send({"error": "页面不存在。"}, 404)
        decision = self.path == "/api/decisions"
        if self.headers.get_content_type() != "application/json" or (decision and not origin):
            return self.send({"error": "请求格式不受支持。"}, 415)
        try:
            self.server.review.record(self.read_payload(4096), decision)
        except (ValueError, OSError) as exc:
            return self.send({"error": str(exc)}, 400)
        self.send({"ok": True})

    def read_payload(self, limit):
        size = int(self.headers.get("Content-Length", "0"))
        if not 0 < size <= limit:
            raise ValueError("记录过长或为空。")
        payload = json.loads(self.rfile.read(size))
        if not isinstance(payload, dict):
            raise ValueError("记录格式有误。")
        return payload

    def get_job(self):
        address = urlsplit(self.path)
        workspace = self.server.workstation
        if address.path == "/":
            return self.send(PAGE.read_bytes(), mime="text/html")
        if address.path == "/api/jobs":
            return self.send({"jobs": workspace.list()})
        match = JOB_ROUTE.fullmatch(address.path)
        if match and match[2] is None:
            try:
                return self.send(workspace.get(match[1]))
            except MissingTask as exc:
                return self.send({"error": str(exc)}, 404)
        self.send({"error": "页面不存在。"}, 404)

    def post_job(self, origin):
        match = JOB_ROUTE.fullmatch(self.path)
        action = match[2] if match else None
        if self.path != "/api/jobs" and not action:
            return self.send({"error": "页面不存在。"}, 404)
        if self.headers.get_content_type() != "application/json":
            return self.send({"error": "请求格式不受支持。"}, 415)
        if (action in ("decision", "reopen") and not origin) or (action == "submit" and origin):
            return self.send({"error": "请从网页确认方案，从本机 CLI 提交候选。"}, 403)
        workspace = self.server.workstation
        try:
            data = self.read_payload(512 * 1024 if not action else 16 * 1024)
            if not action:
                return self.send({"jobs": workspace.create(data.get("projects"))}, 201)
            return self.send(workspace.change(match[1], action, data))
        except MissingTask as exc:
            return self.send({"error": str(exc)}, 404)
        except (ValueError, OSError, RecursionError) as exc:
            return self.send({"error": str(exc)}, 400)


def request_json(url, path, payload, parser):
    address = urlsplit(url)
    if (address.scheme != "http" or address.hostname != "127.0.0.1" or address.username is not None
            or address.path not in ("", "/") or address.query or address.fragment):
        parser.error("--url 只接受本机评审地址。")
    request = Request(
        url.rstrip("/") + path,
        data=json.dumps(payload).encode() if payload is not None else None,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urlopen(request, timeout=30) as response:
            return json.load(response)
    except HTTPError as exc:
        try:
            message = json.load(exc)["error"]
        except (ValueError, KeyError):
            message = f"请求失败，HTTP {exc.code}。"
        parser.exit(1, message + "\n")
    except (OSError, ValueError):
        parser.exit(1, "本机评审服务未连接或响应无效。\n")


def run_client(args, parser):
    command = args.mode
    root = "/api/jobs"
    payload = None
    if command == "start":
        if args.batch and args.brief is not None:
            parser.error("--brief 与 --batch 不能同时使用")
        if args.name and args.brief is None:
            parser.error("--name 需要配合 --brief")
        try:
            payload = {"projects": json.loads(args.batch.read_text(encoding="utf-8"))} if args.batch else {
                "projects": [{"name": args.name, "brief": args.brief}],
            }
        except (OSError, ValueError) as exc:
            if args.hosted:
                parser.error("无法读取 --batch 文件，请检查文件路径和 JSON 格式。")
            parser.error(str(exc))
    if args.hosted:
        return run_hosted(args, parser, payload)
    if command not in ("start", "jobs"):
        job = args.job
        if command == "note":
            root = f"{root}/{job}/note" if job else "/api/note"
            payload = {"stage": args.stage, "message": args.message}
        else:
            root += f"/{job}"
        if command == "submit":
            root += "/submit"
            payload = {"stage": args.stage, "revision": args.revision, "manifest": str(args.manifest.resolve())}
    data = request_json(args.url, root, payload, parser)
    if command == "note" and not args.job:
        print("进度已记入评审。")
    else:
        print(json.dumps(data, ensure_ascii=False))


def add_client_commands(modes):
    start = modes.add_parser("start", help="创建单个或批量设计任务")
    source = start.add_mutually_exclusive_group(required=True)
    source.add_argument("--name")
    source.add_argument("--batch", type=Path, help="包含 name 和 brief 的 JSON 对象数组")
    start.add_argument("--brief")
    jobs = modes.add_parser("jobs", help="列出任务和当前阶段")
    resume = modes.add_parser("resume", help="读取任务、当前候选和确认记录")
    resume.add_argument("job")
    submit = modes.add_parser("submit", help="为指定任务提交一个环节的候选")
    submit.add_argument("job")
    submit.add_argument("--stage", choices=STEPS, required=True)
    submit.add_argument("--revision", type=int, required=True, help="resume 返回的任务版本")
    submit.add_argument("--manifest", type=Path, required=True)
    note = modes.add_parser("note", help="记录设计进度或建议")
    note.add_argument("--job", help="工作台任务 ID。旧版单任务服务可省略")
    note.add_argument("--stage", choices=(*STEPS, "final"), required=True)
    note.add_argument("--message", required=True)
    for command in (start, jobs, resume, submit, note):
        connection = command.add_mutually_exclusive_group()
        connection.add_argument("--url", default="http://127.0.0.1:8765", help="本机评审地址")
        connection.add_argument("--hosted", action="store_true", help="连接 MUSE AV 托管工作台")


def main():
    """启动本地 Logo 工作台，或创建、接续、评审设计任务。"""
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    server = modes.add_parser("serve")
    mode = server.add_mutually_exclusive_group(required=True)
    mode.add_argument("--state", type=Path, help="旧版单任务评审状态文件")
    mode.add_argument("--workspace", type=Path, help="保存工作台任务的目录")
    server.add_argument("--shape-manifest", type=Path)
    server.add_argument("--color-manifest", type=Path)
    server.add_argument("--title", default="Logo 评审")
    server.add_argument("--port", type=int, default=8765)
    add_client_commands(modes)
    args = parser.parse_args()
    if args.mode != "serve":
        run_client(args, parser)
        return
    if args.workspace:
        if args.shape_manifest or args.color_manifest:
            parser.error("--workspace 内的候选通过 submit 提交")
        with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as service:
            service.workstation = Workstation(args.workspace.resolve())
            serve(service)
        return
    state = args.state.resolve()
    state.parent.mkdir(parents=True, exist_ok=True)
    with state.with_suffix(state.suffix + ".lock").open("a") as guard:
        try:
            fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            parser.exit(1, "该评审已有服务在运行。\n")
        with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as service:
            service.review = Review(state, args.shape_manifest, args.color_manifest, args.title)
            serve(service)


def serve(service):
    print(f"http://127.0.0.1:{service.server_port}/", flush=True)
    try:
        service.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
