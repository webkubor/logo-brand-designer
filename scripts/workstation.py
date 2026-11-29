"""保存网页与设计 CLI 共用的任务、候选和确认记录。"""

import hashlib
import json
import re
import sqlite3
import xml.etree.ElementTree as ET
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from build_review import load_manifest, split_name


STEPS = ("shape", "color", "texture", "style")
LABELS = dict(zip(STEPS, ("形态", "配色", "质感", "风格")))
PAGE = Path(__file__).with_name("workstation.html")
JOB_ROUTE = re.compile(r"/api/jobs/([a-f0-9]{32})(?:/(decision|note|reopen|submit))?")


class MissingTask(ValueError):
    pass


def required(value, name, maximum):
    if not isinstance(value, str) or not value.strip() or len(value) > maximum:
        raise ValueError(f"{name}需要填写，最多 {maximum} 字。")
    return value.strip()


def stamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def summary(job):
    return {key: value for key, value in job.items() if key not in ("candidates", "events")}


def signature(source):
    """Compare drawing structure while allowing new paint and gradient stops."""
    ignored_elements = {"title", "desc", "linearGradient", "radialGradient", "stop"}
    ignored_attrs = {"aria-label", "aria-labelledby", "aria-describedby", "role"}

    def geometry(node):
        tag = split_name(node.tag)[1]
        if tag in ignored_elements:
            return None
        children = [item for child in node if (item := geometry(child)) is not None]
        if tag == "defs" and not children:
            return None
        attrs = {
            name: ("paint" if name in {"fill", "stroke"} and value != "none" else value)
            for name, value in node.attrib.items() if name not in ignored_attrs
        }
        return [tag, attrs, children]

    return hashlib.sha256(json.dumps(geometry(ET.fromstring(source)), sort_keys=True).encode()).hexdigest()


def candidates_from(path):
    candidates = []
    for record in load_manifest(path)["projects"]:
        main = record["assets"]["asset"]
        alternate = record["assets"]["darkAsset"]
        if not main["svg"] or (alternate and not alternate["svg"]):
            raise ValueError("工作台候选需要可检查轮廓的 SVG。")
        rationale = required(" ".join(record["rationale"]), "候选设计理由", 2000)
        candidate = {
            "id": required(record["id"], "候选编号", 100),
            "name": required(record["name"], "候选名称", 120),
            "rationale": rationale, "light": main["dataUri"],
            "dark": alternate["dataUri"] if alternate else main["dataUri"],
            "geometry": signature(main["svg"]),
            "darkGeometry": signature(alternate["svg"]) if alternate else signature(main["svg"]),
            "tokens": record["tokens"],
        }
        evidence = [candidate["name"], rationale, main["sha256"], (alternate or main)["sha256"], record["tokens"]]
        candidate["sha"] = hashlib.sha256(json.dumps(evidence, sort_keys=True).encode()).hexdigest()
        candidates.append(candidate)
    if len(candidates) > 20 or len(json.dumps(candidates)) > 4 * 1024 * 1024:
        raise ValueError("每轮最多提交 20 个候选，总大小上限 4 MiB。")
    return candidates


class Workstation:
    """在 SQLite 事务中推进任务，同时保留阶段和历史记录。"""
    def __init__(self, directory):
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.path = directory / "designs.sqlite3"
        self.path.touch(mode=0o600, exist_ok=True)
        with closing(self.connect()) as db:
            db.execute("CREATE TABLE IF NOT EXISTS jobs (id TEXT PRIMARY KEY, overview TEXT NOT NULL, data TEXT NOT NULL)")
            db.commit()

    def connect(self):
        return sqlite3.connect(self.path, timeout=10)

    def list(self):
        with closing(self.connect()) as db:
            return [json.loads(row[0]) for row in db.execute("SELECT overview FROM jobs ORDER BY rowid DESC")]

    @staticmethod
    def read(db, job_id):
        row = db.execute("SELECT data FROM jobs WHERE id = ?", (job_id,)).fetchone()
        if row is None:
            raise MissingTask("这个设计任务不存在。")
        return json.loads(row[0])

    def get(self, job_id):
        with closing(self.connect()) as db:
            return self.read(db, job_id)

    def create(self, entries):
        if not isinstance(entries, list) or not 1 <= len(entries) <= 20:
            raise ValueError("一次可以发起 1 到 20 个设计任务。")
        batch = uuid4().hex if len(entries) > 1 else None
        jobs = []
        for entry in entries:
            if not isinstance(entry, dict):
                raise ValueError("每个项目需要名称和设计需求。")
            job = {
                "id": uuid4().hex, "batchId": batch, "name": required(entry.get("name"), "项目名称", 100),
                "brief": required(entry.get("brief"), "设计需求", 3000),
                "stage": STEPS[0], "revision": 0, "decisions": {},
                "candidates": {step: [] for step in STEPS}, "events": [],
            }
            jobs.append(job)
        with closing(self.connect()) as db, db:
            db.executemany("INSERT INTO jobs VALUES (?, ?, ?)", [
                (job["id"], json.dumps(summary(job)), json.dumps(job)) for job in jobs
            ])
        return [summary(job) for job in jobs]

    def change(self, job_id, action, data):
        step = data.get("stage")
        if step not in STEPS:
            raise ValueError("未知设计环节。")
        options = candidates_from(Path(required(data.get("manifest"), "清单路径", 4096))) if action == "submit" else None
        with closing(self.connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            job = self.read(db, job_id)
            if action != "note" and (type(data.get("revision")) is not int or data["revision"] != job["revision"]):
                raise ValueError("任务已更新，请刷新或重新接续后再操作。")
            idx = STEPS.index(step)
            if any(previous not in job["decisions"] for previous in STEPS[:idx]):
                raise ValueError("请先确认前一环节。")
            event = {"time": stamp(), "kind": action, "stage": step, "message": ""}
            if action == "submit":
                if step == "color":
                    base = self.selected(job, "shape")
                    for item in options:
                        if any(item[key] != base[key] for key in ("geometry", "darkGeometry")):
                            raise ValueError("配色候选必须沿用已确认形态。请从该轮廓的 SVG 改色。")
                if options == job["candidates"][step]:
                    return summary(job)
                if step in job["decisions"]:
                    raise ValueError("此环节已有确认。需重新选择时，请先在网页撤回该环节的确认。")
                job["candidates"][step] = options
                event["message"] = f"已提交 {len(options)} 个候选。"
            elif action == "decision":
                chosen = next((item for item in job["candidates"][step]
                               if item["id"] == data.get("candidate") and item["sha"] == data.get("sha")), None)
                if chosen is None:
                    raise ValueError("候选已更新，请刷新后再确认。")
                event["choice"] = {key: chosen[key] for key in ("id", "name", "sha")}
                if job["decisions"].get(step) == event["choice"]:
                    return summary(job)
                self.clear_after(job, idx + 1)
                job["decisions"][step] = event["choice"]
            elif action == "reopen":
                if step not in job["decisions"]:
                    return summary(job)
                job["decisions"].pop(step)
                self.clear_after(job, idx + 1)
                event["message"] = f"已撤回{LABELS[step]}确认。"
            else:
                event["message"] = required(data.get("message"), "建议", 500)
            job["stage"] = next((part for part in STEPS if part not in job["decisions"]), None)
            job["revision"] += 1
            job["events"].append(event)
            db.execute("UPDATE jobs SET overview = ?, data = ? WHERE id = ?",
                       (json.dumps(summary(job)), json.dumps(job), job_id))
        return summary(job)

    @staticmethod
    def clear_after(job, index):
        for later in STEPS[index:]:
            job["decisions"].pop(later, None)
            job["candidates"][later] = []

    @staticmethod
    def selected(job, step):
        choice = job["decisions"].get(step)
        return next((item for item in job["candidates"][step]
                     if choice and item["id"] == choice["id"] and item["sha"] == choice["sha"]), None)
