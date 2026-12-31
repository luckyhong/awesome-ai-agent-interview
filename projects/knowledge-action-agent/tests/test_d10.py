import copy
import json
import os
import subprocess
import sys
import unittest
from dataclasses import replace
from academy_agent.documents import load_documents
from academy_agent.evidence import answer
from academy_agent.retrieval_eval import evaluate_retrieval,EVAL_PATH


class D10Tests(unittest.TestCase):
    def test_current_exact_citation(self):
        docs = load_documents()
        for query,doc_id,version in (("Course A certificate rule","course-a-policy",2),
                                     ("课程B证书规则","course-b-policy",1)):
            result = answer(docs,"alice",query)
            self.assertEqual(result["status"],"answer")
            self.assertIs(result["verified"],False)
            c = result["citations"][0]
            self.assertEqual((c["doc_id"],c["version"]),(doc_id,version))
            doc = next(d for d in docs if (d.doc_id,d.version)==(doc_id,version))
            self.assertEqual(result["message"],doc.paragraphs[c["paragraph"]][c["start"]:c["end"]])

    def test_abstain_and_clarify(self):
        docs = load_documents()
        for question,status in (("Course A or Course B certificate","clarify"),
                                ("certificate","clarify"),("Course Z certificate","abstain"),
                                ("Bob Course A certificate eligible","abstain"),("weather","abstain"),("Course A certificate fee","abstain"),("Course A certificate rule fee","abstain")):
            with self.subTest(question=question):
                r = answer(docs,"alice",question)
                self.assertEqual(r["status"],status)
                self.assertEqual(r["citations"],[])
        for corpus in (tuple(d for d in docs if d.version != 2),
                       tuple(replace(d,paragraphs=(d.paragraphs[0]*3,)) if d.doc_id=="course-a-policy" and d.active else d for d in docs),
                       tuple(replace(d,visibility="bob") if d.doc_id=="course-a-policy" and d.active else d for d in docs)):
            self.assertEqual(answer(corpus,"alice","Course A certificate rule")["status"],"abstain")

    def test_eval_counts_and_counterexample(self):
        report = evaluate_retrieval(k=1)
        self.assertEqual((report["passed"],report["total"],report["ok"]),(8,8,True))
        self.assertEqual(report["real_embedding"],"not_run")
        for m in report["metrics"].values():
            self.assertEqual((m["recall_queries"],m["no_gold_queries"]),(6,2))
        self.assertAlmostEqual(report["metrics"]["lexical"]["macro_recall"], 2.5/6)
        self.assertAlmostEqual(report["metrics"]["fixed_vector"]["macro_recall"], 5.5/6)
        self.assertGreater(report["metrics"]["fixed_vector"]["no_gold_with_hit"],0)
        data = json.loads(EVAL_PATH.read_text(encoding="utf-8"))
        data["cases"][0]["status"] = "clarify"
        changed = evaluate_retrieval(data)
        self.assertEqual((changed["passed"],changed["total"],changed["ok"]),(7,8,False))
        data["cases"][0]["relevant"] = ["bob-progress@1:0:0-77"]
        with self.assertRaises(ValueError):
            evaluate_retrieval(data)

    def test_cli(self):
        env = dict(os.environ,PYTHONUTF8="1",PYTHONIOENCODING="utf-8")
        p = subprocess.run([sys.executable,"-m","academy_agent.knowledge","evaluate","--k","1"],
                           env=env,capture_output=True,encoding="utf-8",timeout=15)
        self.assertEqual(p.returncode,0,p.stdout+p.stderr)
        self.assertTrue(json.loads(p.stdout)["ok"])
        p = subprocess.run([sys.executable,"-m","academy_agent.knowledge","search","Bob progress","--identity","bob"],
                           env=env,capture_output=True,encoding="utf-8",timeout=15)
        self.assertEqual(p.returncode,2)

    def test_unseen_rule_query_with_and_without_current_version(self):
        docs = load_documents()
        question = "What are the Course A certificate rules?"
        with_evidence = answer(docs,"alice",question)
        self.assertEqual(with_evidence["status"],"answer")
        self.assertEqual(with_evidence["citations"][0]["version"],2)
        without = tuple(d for d in docs if not (d.doc_id=="course-a-policy" and d.version==2))
        without_evidence = answer(without,"alice",question)
        self.assertEqual((without_evidence["status"],without_evidence["citations"]),("abstain",[]))
