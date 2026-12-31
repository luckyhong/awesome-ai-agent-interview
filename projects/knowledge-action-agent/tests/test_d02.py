import json
import os
import sys
from contextlib import redirect_stdout
from io import StringIO
import unittest
from unittest.mock import patch
from academy_agent.cli import main
from academy_agent.models import FixtureModel, ScriptedModel, ModelFailure, RawReply, key
from academy_agent.service import ask
from test_d01 import cli


class D02Tests(unittest.TestCase):
    def test_P02_01_swap_model(self):
        q = "What is the course A certificate rule?"
        first = FixtureModel()
        second = FixtureModel({key(q): {"kind": "clarify", "text": "Which course?"}})
        self.assertEqual(ask(q, first).status, "answer")
        self.assertEqual(ask(q, second).status, "clarify")
        self.assertEqual(ask("unknown", first).status, "abstain")

    def test_P02_02_no_network(self):
        with patch("socket.socket.connect", side_effect=AssertionError("network prohibited")) as connect:
            answer = ask("课程 A 的证书规则是什么？", FixtureModel())
            self.assertEqual(answer.status, "answer")
            with patch.object(sys, "argv", ["academy_agent", "ask", "--json", "课程 A 的证书规则是什么？"]), patch.dict(os.environ, {"OPENAI_API_KEY": "synthetic-key"}), redirect_stdout(StringIO()) as out:
                self.assertEqual(main(), 0)
                self.assertEqual(json.loads(out.getvalue())["mode"], "fixture")
            connect.assert_not_called()
        output = cli("ask", "--json", "课程 A 的证书规则是什么？")
        self.assertEqual(output.returncode, 0, output.stdout)
        self.assertEqual(json.loads(output.stdout)["mode"], "fixture")

    def test_P02_03_typed_failure(self):
        model = ScriptedModel([ModelFailure("model_error")])
        result = ask("query", model)
        self.assertEqual((result.status, result.error_code, result.exit_code),
                         ("error", "model_error", 1))
        self.assertIs(result.verified, False)

    def test_P02_04_attempts(self):
        model = ScriptedModel([RawReply('{"kind":"answer","text":"one"}', {"total_tokens": 999})])
        result = ask("query", model)
        self.assertEqual(result.attempts, len(model.calls))
        self.assertEqual(len(model.calls), 1)
        self.assertIsNone(result.usage)
        self.assertIsNone(result.error_code)


if __name__ == "__main__":
    unittest.main()
