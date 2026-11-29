"""通过真实 CLI 参数解析与模拟 HTTPS 响应核对托管接口和凭据边界。"""

import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from email.message import Message
from pathlib import Path
from unittest.mock import patch
from urllib.request import HTTPHandler, HTTPSHandler
from urllib.response import addinfourl
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import review_workbench


API = "https://manager.museav.top/api/logo-design"
JOB = "3519ee8d-761a-4ec4-96ae-f70edcb07d16"
TOKEN = "sk-agent_" + uuid4().hex
TOKEN_ENV = "MUSEAV_LOGO_AGENT_TOKEN"
SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" role="img" aria-label="形"><title>形</title><circle cx="16" cy="16" r="8"/></svg>'
TOKENS = {"primary": "#111", "accent": "#333", "onLight": "#111", "onDark": "#fff", "background": "transparent"}


class HostedWorkstationTests(unittest.TestCase):
    def setUp(self):
        self.status = 200
        self.body = {"jobs": [{"id": JOB, "stage": "shape", "revision": 0}]}
        self.location = None
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.root = Path(self.scratch.name)
        self.https = self.start_patch(patch.object(HTTPSHandler, "https_open", side_effect=self.respond))
        self.http = self.start_patch(patch.object(HTTPHandler, "http_open", side_effect=self.respond))
        self.start_patch(patch("urllib.request.getproxies", return_value={}))
        self.start_patch(patch.dict(os.environ, {TOKEN_ENV: TOKEN}))

    def start_patch(self, patcher):
        self.addCleanup(patcher.stop)
        return patcher.start()

    def respond(self, request):
        headers = Message()
        if self.location:
            headers["Location"] = self.location
        response = addinfourl(io.BytesIO(json.dumps(self.body).encode()), headers, request.full_url, self.status)
        response.msg = "mock response"
        return response

    def cli(self, *args, error=None):
        stdout, stderr = io.StringIO(), io.StringIO()
        with patch.object(sys, "argv", ["review_workbench.py", *map(str, args)]):
            with redirect_stdout(stdout), redirect_stderr(stderr):
                if error is None:
                    review_workbench.main()
                else:
                    with self.assertRaises(SystemExit) as exited:
                        review_workbench.main()
                    self.assertNotEqual(exited.exception.code, 0)
        output = stdout.getvalue() + stderr.getvalue()
        self.assertNotIn(TOKEN, output)
        if error is not None:
            self.assertIn(error, stderr.getvalue())
            self.assertEqual(stdout.getvalue(), "")
            return None
        self.assertEqual(stderr.getvalue(), "")
        return json.loads(stdout.getvalue())

    def assert_request(self, url, method, payload=None):
        request = self.https.call_args.args[0]
        self.assertEqual(request.full_url, url)
        self.assertEqual(request.get_method(), method)
        self.assertEqual(request.get_header("Authorization"), f"Bearer {TOKEN}")
        frontmatter = (ROOT / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
        version = next(line.split(":", 1)[1].strip() for line in frontmatter.splitlines()
                       if line.startswith("version:"))
        self.assertEqual(request.get_header("User-agent"), f"logo-brand-designer/{version}")
        self.assertIsNone(request.get_header("Origin"))
        if payload is None:
            self.assertIsNone(request.data)
        else:
            self.assertEqual(json.loads(request.data), payload)

    def test_jobs_start_resume_and_note(self):
        projects = [{"name": "测试项目", "brief": "设计标识"}]
        self.assertEqual(self.cli("jobs", "--hosted"), self.body)
        self.assert_request(API, "GET")
        self.cli("start", "--hosted", "--name", "测试项目", "--brief", "设计标识")
        self.assert_request(API, "POST", {"action": "start", "projects": projects})
        batch = self.root / "batch.json"
        projects = [*projects, {"name": "项目 B", "brief": "更新标识"}]
        batch.write_text(json.dumps([{**item, "manifest": str(batch)} for item in projects]), encoding="utf-8")
        self.cli("start", "--hosted", "--batch", batch)
        self.assert_request(API, "POST", {"action": "start", "projects": projects})
        self.body = {"id": JOB, "stage": "texture", "revision": 7}
        self.assertEqual(self.cli("resume", JOB, "--hosted"), self.body)
        self.assert_request(f"{API}?id={JOB}", "GET")
        self.cli("note", "--hosted", "--job", JOB, "--stage", "texture", "--message", "待评审")
        self.assert_request(API, "POST", {"action": "note", "id": JOB, "stage": "texture", "message": "待评审"})

    def test_submit_sends_only_candidate_contents(self):
        dark = SVG.replace("<circle", '<circle fill="#fff"')
        (self.root / "light.svg").write_bytes(SVG.encode("utf-8-sig"))
        (self.root / "dark.svg").write_text(dark, encoding="utf-8")
        manifest = self.root / "private.json"
        candidate = {"id": "a", "name": "方案 A", "tokens": TOKENS, "rationale": ["轮廓简洁。", "便于缩小。"]}
        manifest.write_text(json.dumps({"projects": [
            {**candidate, "asset": "light.svg", "darkAsset": "dark.svg", "oldAsset": "light.svg"},
            {**candidate, "id": "b", "asset": "light.svg"},
        ]}), encoding="utf-8")
        expected = {**candidate, "rationale": "轮廓简洁。 便于缩小。", "svg": SVG}
        args = ("submit", JOB, "--hosted", "--stage", "style", "--revision", 9, "--manifest", manifest)
        self.cli(*args)
        self.assert_request(API, "POST", {"action": "submit", "id": JOB, "stage": "style", "revision": 9,
                                           "candidates": [{**expected, "darkSvg": dark}, {**expected, "id": "b"}]})
        self.https.reset_mock()
        (self.root / "light.svg").write_text("<svg>", encoding="utf-8")
        self.cli(*args, error="无效 SVG XML")
        self.https.assert_not_called()

    def test_only_dedicated_token_and_fixed_origin(self):
        self.cli("jobs", "--hosted", "--url", "https://manager.museav.top", error="--url")
        self.cli("resume", "not-a-uuid", "--hosted", error="UUID")
        self.cli("note", "--hosted", "--stage", "shape", "--message", "待评审", error="UUID")
        self.cli("note", "--hosted", "--job", JOB, "--stage", "final", "--message", "待评审", error="style")
        with patch.dict(os.environ, {TOKEN_ENV: "", "MUSEAV_API_KEY": TOKEN}):
            self.cli("jobs", "--hosted", error=TOKEN_ENV)
        with patch.dict(os.environ, {TOKEN_ENV: "wrong-token"}):
            self.cli("jobs", "--hosted", error=TOKEN_ENV)
        self.http.assert_not_called()
        self.https.assert_not_called()

    def test_redirects_and_response_echoes_keep_token_private(self):
        self.body = {"error": f"server echoed {TOKEN}"}
        for status, location, command in (
            (302, "http://127.0.0.1:8765/elsewhere", ("jobs",)),
            (303, "https://manager.museav.top/elsewhere", ("note", "--job", JOB, "--stage", "shape", "--message", "待评审")),
            (307, "https://example.com/elsewhere", ("jobs",)),
        ):
            with self.subTest(status=status):
                self.status, self.location = status, location
                self.https.reset_mock()
                self.cli(*command, "--hosted", error=str(status))
                self.https.assert_called_once()
                self.http.assert_not_called()
        self.status, self.location = 403, None
        self.cli("jobs", "--hosted", error="logo:design")
        self.status = 200
        self.assertEqual(self.cli("jobs", "--hosted"), {"error": "server echoed [已隐藏]"})


if __name__ == "__main__":
    unittest.main()
