import os
from pathlib import Path
import subprocess
import sys
import unittest


class D28Tests(unittest.TestCase):
    def test_container_entry_not_native_default(self):
        env={**os.environ}
        env.pop("ACADEMY_CONTAINER_DEMO",None)
        p=subprocess.run([sys.executable,"-m","academy_agent.container_entry"],
                         env=env,capture_output=True,text=True,timeout=10)
        self.assertNotEqual(p.returncode,0)
        self.assertIn("academy_agent.serve",p.stderr)

    def test_deployment_manifest_boundaries(self):
        root=Path(__file__).resolve().parents[1]
        docker=(root/"Dockerfile").read_text(encoding="utf-8")
        compose=(root/"compose.yaml").read_text(encoding="utf-8")
        ignore=(root/".dockerignore").read_text(encoding="utf-8")
        self.assertIn("USER 10001:10001",docker)
        self.assertNotIn("COPY . .",docker)
        self.assertIn('"127.0.0.1:8765:8765"',compose)
        self.assertEqual(compose.count("academy-data:/data"),2)
        self.assertEqual(compose.count("read_only: true"),2)
        self.assertTrue(ignore.startswith("**"))
        self.assertNotIn("!*.sqlite3",ignore)
