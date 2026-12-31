import json
import os
import sys
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
from academy_agent.cli import main
from academy_agent.live import OpenAIResponsesModel
from academy_agent.models import ModelFailure, RawReply, ScriptedModel, FixtureModel
from academy_agent.service import ask

Q = "What is the course A certificate rule?"
GOOD = RawReply('{"kind":"abstain","text":"No evidence."}')
FAKE_KEY = "synthetic-key-not-a-real-credential"


def envelope(**extra):
    return json.dumps({
        "status": "completed",
        "output": [{"type": "message", "role": "assistant", "status": "completed",
                    "content": [{"type": "output_text", "text": GOOD.text}]}],
        "usage": {"input_tokens": 3, "output_tokens": 4, "total_tokens": 7},
        **extra,
    }).encode()


class D04Tests(unittest.TestCase):
    def test_P04_01_success(self):
        result = ask(Q, ScriptedModel([GOOD]), wait=lambda _: self.fail("unexpected wait"))
        self.assertEqual((result.status, result.attempts), ("abstain", 1))

    def test_P04_02_retry_known_rejection(self):
        model = ScriptedModel([ModelFailure("rate_limited", 0.1), GOOD])
        waits = []
        result = ask(Q, model, wait=waits.append, budget=2)
        self.assertEqual((result.status, result.attempts, len(model.calls)), ("abstain", 2, 2))
        self.assertEqual(waits, [0.1])

    def test_P04_03_timeout_unknown(self):
        for failure, code in ((TimeoutError(), "timeout_unknown"),
                              (OSError(), "network_unknown"),
                              (ModelFailure("timeout_unknown"), "timeout_unknown"),
                              (ModelFailure("rate_limited"), "rate_limited")):
            model = ScriptedModel([failure, GOOD])
            result = ask(Q, model, wait=lambda _: self.fail("unexpected wait"))
            self.assertEqual((result.status, result.error_code, result.attempts, len(model.calls)),
                             ("error", code, 1, 1))
            self.assertIsNone(result.usage)

    def test_P04_04_budget_and_configuration(self):
        for budget in (0, -1, 3, True):
            model = ScriptedModel([GOOD])
            result = ask(Q, model, budget=budget)
            self.assertEqual(result.error_code, "budget_exhausted" if budget == 0 else "configuration")
            self.assertEqual((len(model.calls), result.attempts), (0, 0))
        for timeout in (0, float("nan"), 31, True):
            model = ScriptedModel([GOOD])
            self.assertEqual(ask(Q, model, timeout=timeout).error_code, "configuration")
            self.assertEqual(len(model.calls), 0)
        model = ScriptedModel([ModelFailure("rate_limited", 0), GOOD])
        result = ask(Q, model, budget=1, wait=lambda _: self.fail("unexpected wait"))
        self.assertEqual((result.error_code, result.attempts, len(model.calls)),
                         ("budget_exhausted", 1, 1))
        for delay in (None, 3, float("nan"), True):
            model = ScriptedModel([ModelFailure("rate_limited", delay), GOOD])
            self.assertEqual(ask(Q, model, wait=lambda _: self.fail("unexpected wait")).attempts, 1)

    def test_P04_05_offline_and_secret_safety(self):
        with patch("socket.socket.connect", side_effect=AssertionError("network prohibited")) as connect:
            self.assertEqual(ask(Q, FixtureModel()).status, "answer")
            for argv in (
                ["ask", "--json", Q, "--live"],
                ["ask", "--json", Q, "--live", "--accept-cost", "--model", "fixture-id"],
                ["ask", "--json", "private-question", "--live", "--accept-cost", "--model", "fixture-id"],
            ):
                with patch.object(sys, "argv", ["academy_agent", *argv]), patch.dict(os.environ, {}, clear=True), redirect_stdout(StringIO()) as out:
                    self.assertEqual(main(), 1)
                    self.assertEqual(json.loads(out.getvalue())["error_code"], "configuration")
            connect.assert_not_called()
        with patch.object(sys, "argv", ["academy_agent", "ask", "--json", Q, "--live",
                                        "--accept-cost", "--model", "fixture-id"]), patch.dict(os.environ, {"OPENAI_API_KEY": FAKE_KEY}), patch("socket.socket.connect", side_effect=AssertionError("network prohibited")) as connect, redirect_stdout(StringIO()) as out:
            # Default callable is bound at definition; patch the adapter class
            # construction instead to exercise the CLI safely and inspect errors.
            with patch("academy_agent.live.OpenAIResponsesModel", return_value=ScriptedModel([ModelFailure(FAKE_KEY)])):
                self.assertEqual(main(), 1)
                self.assertNotIn(FAKE_KEY, out.getvalue())
                self.assertEqual(json.loads(out.getvalue())["error_code"], "model_error")
            connect.assert_not_called()

    def test_live_contract_with_mock_exchange(self):
        calls = []
        def exchange(body, headers, timeout):
            payload = json.loads(body)
            self.assertEqual(payload["model"], "fixture-id")
            self.assertFalse(payload["store"])
            self.assertEqual(payload["max_output_tokens"], 1024)
            self.assertEqual(payload["text"]["format"]["type"], "json_schema")
            self.assertEqual(payload["input"], Q)
            self.assertEqual(headers["Authorization"], "Bearer " + FAKE_KEY)
            calls.append(timeout)
            return 200, {}, envelope()
        model = OpenAIResponsesModel(FAKE_KEY, "fixture-id", exchange=exchange)
        result = ask(Q, model, mode="live", budget=1)
        self.assertEqual((result.status, result.mode, result.attempts), ("abstain", "live", 1))
        self.assertEqual(result.usage, {"input_tokens":3,"output_tokens":4,"total_tokens":7})
        self.assertIs(result.verified, False)
        private = ask("private data", model, mode="live", budget=1)
        self.assertEqual((private.error_code, private.attempts), ("configuration", 0))
        self.assertEqual(len(calls), 1)

    def test_invalid_output_preserves_known_usage(self):
        result = ask(Q, ScriptedModel([RawReply("not json", {
            "input_tokens": 3, "output_tokens": 4, "total_tokens": 7})]),
            mode="live", budget=1)
        self.assertEqual((result.status, result.error_code), ("error", "invalid_response"))
        self.assertEqual(result.usage, {"input_tokens": 3, "output_tokens": 4, "total_tokens": 7})
        self.assertIs(result.verified, False)

    def test_live_retry_requires_confirmed_rejection(self):
        outcomes = [
            (429, {"Retry-After": "0.1"}, b'{"error":{"code":"rate_limit_exceeded"}}'),
            (200, {}, envelope()),
        ]
        waits = []
        calls = []
        def exchange(*args):
            calls.append(1)
            return outcomes.pop(0)
        result = ask(Q, OpenAIResponsesModel(FAKE_KEY, "fixture-id", exchange),
                     mode="live", budget=2, wait=waits.append)
        self.assertEqual((result.status, result.attempts, len(calls)), ("abstain", 2, 2))
        self.assertEqual(waits, [0.1])

    def test_live_failures_with_mock_exchange(self):
        refusals = envelope(output=[{"type":"message","role":"assistant","status":"completed",
                   "content":[{"type":"refusal","refusal":"No."}]}])
        wrong_type = envelope(output=[{"type":"function_call","name":"write"}])
        for status, headers, body, expected in [
            (429, {"Retry-After": "0"}, b'{"error":{"code":"insufficient_quota"}}', "provider_error"),
            (429, {"Retry-After": "100"}, b'{"error":{"code":"rate_limit_exceeded"}}', "rate_limited"),
            (302, {"Location": "https://untrusted.invalid/"}, b"", "provider_error"),
            (200, {}, envelope(status="incomplete"), "invalid_response"),
            (200, {}, refusals, "model_refusal"),
            (200, {}, wrong_type, "invalid_response"),
            (200, {}, b"x"*65537, "invalid_response"),
        ]:
            with self.subTest(expected=expected, status=status):
                calls=[]
                def exchange(*args):
                    calls.append(1)
                    return status, headers, body
                model = OpenAIResponsesModel(FAKE_KEY, "fixture-id", exchange=exchange)
                result = ask(Q, model, mode="live", budget=2, wait=lambda _: self.fail("unexpected wait"))
                self.assertEqual(result.error_code, expected)
                self.assertEqual(len(calls),1)
                self.assertEqual(result.mode,"live")
                self.assertIsNone(result.usage)


if __name__ == "__main__":
    unittest.main()
