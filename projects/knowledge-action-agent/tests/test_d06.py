import copy
import json
from pathlib import Path
import tempfile
import unittest
from academy_agent.documents import load_documents, visible_documents, CORPUS_PATH


class D06Tests(unittest.TestCase):
    def test_version_and_visibility(self):
        docs = load_documents()
        self.assertEqual(len(docs), 6)
        for identity, own, forbidden in (("alice","alice-progress","bob-progress"),("bob","bob-progress","alice-progress")):
            ids = {(d.doc_id,d.version) for d in visible_documents(docs,identity)}
            self.assertIn((own,1),ids)
            self.assertNotIn((forbidden,1),ids)
            self.assertIn(("course-a-policy",2),ids)
            self.assertNotIn(("course-a-policy",1),ids)
        with self.assertRaises(ValueError):
            visible_documents(docs,"mallory")

    def test_invalid_corpus_rejected(self):
        original = json.loads(CORPUS_PATH.read_text(encoding="utf-8"))
        variants = []
        for field, value in (("version",True),("version",0),("active",1),("visibility","everyone"),
                             ("paragraphs",[]),("paragraphs",[" "]),("paragraphs",["\ud800"]),("doc_id","../private")):
            data = copy.deepcopy(original)
            data["documents"][0][field] = value
            variants.append(data)
        data = copy.deepcopy(original)
        data["documents"][0]["active"] = True
        variants.append(data)
        data = copy.deepcopy(original)
        data["documents"].append(data["documents"][0])
        variants.append(data)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/"bad.json"
            for n, data in enumerate(variants):
                with self.subTest(n=n):
                    path.write_text(json.dumps(data),encoding="utf-8")
                    with self.assertRaises(ValueError):
                        load_documents(path)
            path.write_text('{"schema":"week2-v0.2","schema":"week2-v0.2","documents":[]}',encoding="utf-8")
            with self.assertRaises(ValueError):
                load_documents(path)
