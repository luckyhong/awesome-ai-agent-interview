import json
import os
import subprocess
import sys
import unittest
from academy_agent.contracts import validate_question, echo
from academy_agent.stage import STAGE


def cli(*args):
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
    return subprocess.run([sys.executable, "-m", "academy_agent", *args],
                          capture_output=True, encoding="utf-8", env=env, timeout=15)


class D01Tests(unittest.TestCase):
    def test_P01_01_echo_bilingual(self):
        for text in ("课程 A", "Course A", "汉" * 500):
            with self.subTest(text=text[:10]):
                self.assertEqual(validate_question(text), text)
                result = echo(text)
                self.assertEqual((result.status, result.message, result.attempts),
                                 ("echo", text, 0))
                self.assertIs(result.verified, False)

    def test_P01_02_invalid_input_and_command(self):
        for text in ("", "  \t", "汉" * 501, "\ud800", None):
            with self.subTest(text=repr(text)[:20]):
                with self.assertRaises(ValueError):
                    validate_question(text)
                self.assertEqual(echo(text).exit_code, 2)
        self.assertEqual(cli("unknown").returncode, 2)
        self.assertEqual(cli("ask", "--json", " ").returncode, 2)

    def test_P01_03_cli_json(self):
        p = cli("ask", "--echo", "--json", "课程 A")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        obj = json.loads(p.stdout)
        self.assertEqual(set(obj), {"status", "message", "mode", "verified",
                                    "attempts", "usage", "error_code"})
        self.assertEqual(obj["status"], "echo")
        self.assertEqual(obj["message"], "课程 A")
        self.assertIs(obj["verified"], False)
        self.assertEqual(obj["attempts"], 0)
        self.assertIsNone(obj["usage"])
        p = cli("ask", "--echo", "hello")
        self.assertIn("No model called.", p.stdout)
        if STAGE == 1:
            self.assertEqual(json.loads(cli("ask", "--json", "test").stdout)["status"], "echo")


if __name__ == "__main__":
    unittest.main()
