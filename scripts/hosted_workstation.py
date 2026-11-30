"""连接 MUSE AV 托管 Logo 工作台的 Agent API。"""

import json
import os
import re
from http.client import HTTPException
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener
from uuid import UUID

from build_review import load_manifest
from workstation import STEPS, required


API = "https://manager.museav.top/api/logo-design"
TOKEN_ENV = "MUSEAV_LOGO_AGENT_TOKEN"
USER_AGENT = "logo-brand-designer/0.10.1"


class RejectRedirects(HTTPRedirectHandler):
    """把重定向当作请求失败，避免转发令牌和请求体。"""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def hosted_candidates(path):
    """只发送候选元数据和校验后的 UTF-8 SVG 内容。"""
    candidates = []
    for record in load_manifest(path)["projects"]:
        light = record["assets"]["asset"]
        dark = record["assets"]["darkAsset"]
        if not light["svg"] or (dark and not dark["svg"]):
            raise ValueError("托管工作台候选需要 SVG。")
        candidate = {
            "id": record["id"], "name": record["name"],
            "rationale": required(" ".join(record["rationale"]), "候选设计理由", 2000),
            "svg": light["svg"], "tokens": record["tokens"],
        }
        if dark:
            candidate["darkSvg"] = dark["svg"]
        candidates.append(candidate)
    return candidates


def hosted_request(args, start_payload):
    """将工作台命令映射到同一个 HTTPS 端点。"""
    if args.mode == "jobs":
        return API, None
    if args.mode == "start":
        projects = start_payload["projects"]
        if not isinstance(projects, list) or not all(isinstance(item, dict) for item in projects):
            raise ValueError("--batch 需要包含 name 和 brief 的 JSON 对象数组。")
        return API, {"action": "start", "projects": [
            {"name": item.get("name"), "brief": item.get("brief")} for item in projects
        ]}
    try:
        job = str(UUID(args.job)) if args.job else None
    except ValueError:
        job = None
    if job is None:
        raise ValueError("托管工作台需要有效的任务 UUID。")
    if args.mode == "resume":
        return API + "?" + urlencode({"id": job}), None
    if args.stage not in STEPS:
        raise ValueError("托管工作台阶段为 shape、color、texture、style。")
    payload = {"action": args.mode, "id": job, "stage": args.stage}
    if args.mode == "note":
        return API, {**payload, "message": args.message}
    return API, {**payload, "revision": args.revision, "candidates": hosted_candidates(args.manifest)}


def run_hosted(args, parser, start_payload):
    """使用专用 Agent token 调用托管接口。"""
    token = os.environ.get(TOKEN_ENV, "")
    if not re.fullmatch(r"sk-agent_[A-Za-z0-9._~+/-]+=*", token):
        parser.error(f"请通过 {TOKEN_ENV} 提供具备 logo:design 权限的 MUSE AV Agent token。")
    try:
        url, payload = hosted_request(args, start_payload)
    except (OSError, ValueError, RecursionError) as exc:
        parser.error(str(exc).replace(token, "[已隐藏]"))
    request = Request(
        url, data=json.dumps(payload).encode("utf-8") if payload is not None else None,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        },
    )
    try:
        with build_opener(RejectRedirects()).open(request, timeout=30) as response:
            data = json.load(response)
    except HTTPError as exc:
        with exc:
            code = exc.code
        if 300 <= code < 400:
            parser.exit(1, f"托管工作台返回重定向，已停止请求（HTTP {code}）。\n")
        if code in (401, 403):
            parser.exit(1, f"托管工作台拒绝访问（HTTP {code}）。请检查 {TOKEN_ENV} 和 logo:design 权限。\n")
        parser.exit(1, f"托管工作台请求失败（HTTP {code}）。\n")
    except (OSError, ValueError, HTTPException):
        parser.exit(1, "托管工作台未连接或响应无效。\n")
    print(json.dumps(data, ensure_ascii=False).replace(token, "[已隐藏]"))
