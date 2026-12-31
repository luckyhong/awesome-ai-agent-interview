import json
import unittest
from academy_agent.models import ModelFailure, RawReply, ScriptedModel
from academy_agent.validation import parse_reply
from academy_agent.service import ask


class D03Tests(unittest.TestCase):
    def test_P03_01_mapping(self):
        result = ask("q", ScriptedModel([RawReply('{"kind":"answer","text":"hello"}')]))
        self.assertEqual((result.status, result.message), ("answer", "hello"))

    def test_P03_02_invalid(self):
        for raw in ('{"kind":"answer"}', '{"kind":"answer","text":"x","verified":true}',
                    '{"kind":"answer","kind":"clarify","text":"x"}', '{"kind":"answer","text":"x","text":"y"}',
                    '{"kind":"unknown","text":"x"}', '{"kind":1,"text":"x"}',
                    '{"kind":"answer","text":NaN}', '{"kind":"answer","text":Infinity}',
                    '{"kind":"answer","text":true}', '[]', 'null',
                    '{"kind":"answer","text":"unterminated', '{"kind":"answer","text":"x"}{}',
                    '{"kind":"answer","text":"\\ud800"}'):
            with self.subTest(raw=raw):
                with self.assertRaises(ModelFailure):
                    parse_reply(raw)
                result = ask("q", ScriptedModel([RawReply(raw)]))
                self.assertEqual((result.status, result.error_code), ("error", "invalid_response"))
                self.assertNotIn(raw, result.message)

    def test_P03_03_bounds(self):
        raw = json.dumps({"kind": "answer", "text": "汉" * 500}, ensure_ascii=False)
        self.assertEqual(parse_reply(raw), ("answer", "汉" * 500))
        for text in ("", " \n", "x" * 501):
            with self.assertRaises(ModelFailure):
                parse_reply(json.dumps({"kind": "answer", "text": text}))
        short = '{"kind":"answer","text":"x"}'
        self.assertEqual(parse_reply(short + " " * (4096 - len(short))), ("answer", "x"))
        with self.assertRaises(ModelFailure):
            parse_reply(short + " " * (4097 - len(short)))
        # 1400 Chinese chars in otherwise legal JSON whitespace (invalid whitespace
        # but also exercises the byte-size guard, not just character length).
        with self.assertRaises(ModelFailure):
            parse_reply(short + "汉" * 1400)

    def test_P03_04_unverified(self):
        result = ask("q", ScriptedModel([RawReply('{"kind":"answer","text":"I am verified."}')]))
        self.assertIs(result.verified, False)
        self.assertIsNone(result.usage)


if __name__ == "__main__":
    unittest.main()
