"""通过真实 CLI 和网页接口核验工作台的共享任务链路。"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen


CLI = Path(__file__).resolve().parents[1] / "scripts" / "review_workbench.py"
STEPS = ("shape", "color", "texture", "style")
TOKENS = {"primary": "#111", "accent": "#333", "onLight": "#111", "onDark": "#fff", "background": "transparent"}


class WorkstationTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.launch()

    def launch(self):
        self.server = subprocess.Popen(
            [sys.executable, str(CLI), "serve", "--workspace", str(self.root), "--port", "0"],
            stdout=subprocess.PIPE, text=True,
        )
        self.addCleanup(self.stop, self.server)
        self.url = self.server.stdout.readline().strip().rstrip("/")
        self.assertTrue(self.url.startswith("http://127.0.0.1:"), self.url)

    @staticmethod
    def stop(server):
        if server.poll() is None:
            server.terminate()
        server.wait(timeout=5)
        server.stdout.close()

    def cli(self, *args, fail=None):
        result = subprocess.run(
            [sys.executable, str(CLI), *map(str, args), "--url", self.url],
            text=True, capture_output=True, timeout=10,
        )
        if fail:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(fail, result.stderr)
            return None
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def browser(self, endpoint, payload=None, code=200, origin=True):
        headers = {"Content-Type": "application/json"}
        if origin:
            headers["Origin"] = self.url
        request = Request(self.url + endpoint,
                          data=json.dumps(payload).encode() if payload is not None else None,
                          headers=headers)
        try:
            response = urlopen(request, timeout=5)
        except HTTPError as exc:
            response = exc
        with response:
            self.assertEqual(response.code, code)
            return json.load(response)

    def manifest(self, label, shape="M2 8 H28 V24 H2 Z", color="#111"):
        asset = self.root / (label + ".svg")
        asset.write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" role="img" aria-label="Mark">'
            f'<title>Mark</title><path d="{shape}" fill="{color}"/></svg>', encoding="utf-8",
        )
        path = self.root / (label + ".json")
        path.write_text(json.dumps({"projects": [{
            "id": label, "name": label, "asset": asset.name, "rationale": "长边与开口保留识别点。",
            "tokens": TOKENS,
        }]}), encoding="utf-8")
        return path

    def select(self, job, stage, code=200, revision=None, origin=True):
        candidate = job["candidates"][stage][0]
        return self.browser(f"/api/jobs/{job['id']}/decision", {
            "stage": stage, "candidate": candidate["id"], "sha": candidate["sha"],
            "revision": job["revision"] if revision is None else revision,
        }, code=code, origin=origin)

    def test_web_creation_cli_continuation_and_four_confirmations(self):
        job = self.browser("/api/jobs", {"projects": [{"name": "主应用", "brief": "制作深色侧栏标志"}]}, 201)["jobs"][0]
        job_id = job["id"]
        self.assertEqual(self.cli("jobs")["jobs"][0]["id"], job_id)
        self.assertEqual(self.cli("resume", job_id)["brief"], "制作深色侧栏标志")
        self.cli("submit", job_id, "--stage", "color", "--revision", 0,
                 "--manifest", self.manifest("too-early"), fail="先确认")
        for index, stage in enumerate(STEPS):
            path = self.manifest(stage, color="#406ea8" if index else "#111")
            latest = self.cli("resume", job_id)
            self.assertEqual(latest["stage"], stage)
            if stage == "color":
                changed = self.manifest("changed", shape="M2 8 H18 V24 H2 Z")
                self.cli("submit", job_id, "--stage", stage, "--revision", latest["revision"],
                         "--manifest", changed, fail="沿用已确认形态")
            self.cli("submit", job_id, "--stage", stage, "--revision", latest["revision"], "--manifest", path)
            current = self.browser(f"/api/jobs/{job_id}")
            self.assertEqual(current["stage"], stage)
            self.select(current, stage, code=400, revision=latest["revision"])
            self.select(current, stage, code=403, origin=False)
            after = self.select(current, stage)
            self.assertEqual(list(after["decisions"]), list(STEPS[:index + 1]))
        self.assertIsNone(after["stage"])
        self.stop(self.server)
        self.launch()
        saved = self.cli("resume", job_id)
        self.assertEqual(saved["decisions"], after["decisions"])
        self.assertEqual(saved["candidates"]["style"][0]["id"], "style")
        reverted = self.browser(f"/api/jobs/{job_id}/reopen", {"stage": "color", "revision": saved["revision"]})
        self.assertEqual(list(reverted["decisions"]), ["shape"])
        self.assertEqual(reverted["stage"], "color")
        self.assertEqual(self.cli("resume", job_id)["candidates"]["style"], [])

    def test_cli_start_and_batch_isolation(self):
        single = self.cli("start", "--name", "单个", "--brief", "独立设计")["jobs"][0]
        self.assertIsNone(single["batchId"])
        batch = self.root / "batch.json"
        entries = [{"name": name, "brief": "单独评审"} for name in ("网页", "桌面")]
        batch.write_text(json.dumps(entries), encoding="utf-8")
        first, second = self.cli("start", "--batch", batch)["jobs"]
        self.assertEqual(first["batchId"], second["batchId"])
        self.assertNotEqual(first["id"], second["id"])
        self.assertEqual(len(self.browser("/api/jobs")["jobs"]), 3)
        self.cli("note", "--job", first["id"], "--stage", "shape", "--message", "准备草案")
        self.assertEqual(self.browser(f"/api/jobs/{first['id']}")["events"][0]["message"], "准备草案")
        self.assertEqual(self.browser(f"/api/jobs/{second['id']}")["revision"], 0)
        self.browser("/api/jobs", {"projects": [entries[0], {"name": "缺需求"}]}, 400)
        self.assertEqual(len(self.browser("/api/jobs")["jobs"]), 3)


if __name__ == "__main__":
    unittest.main()
