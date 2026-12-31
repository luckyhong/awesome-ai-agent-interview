import unittest
from dataclasses import replace
from academy_agent.documents import load_documents
from academy_agent.vectors import cosine, vector, vector_search
from academy_agent.lexical import lexical_search


class D09Tests(unittest.TestCase):
    def test_cosine_math(self):
        self.assertAlmostEqual(cosine([1,0,0],[1,1,0]),2**-.5)
        self.assertEqual(cosine([1,0,0],[-1,0,0]),-1)
        for v in ([0,0,0],[1,0],[True,0,0],[float("nan"),0,1],[10**400,0,1]):
            with self.subTest(v=v),self.assertRaises(ValueError):
                vector(v)

    def test_fixture_difference_and_no_unknown_vector(self):
        docs = load_documents()
        query = "Course B credential"
        self.assertEqual(lexical_search(docs,"alice",query),())
        self.assertEqual(vector_search(docs,"alice",query,1)[0][1].doc_id,"course-b-policy")
        self.assertEqual(vector_search(docs,"alice","unseen query"),())

    def test_stale_and_private_filtered_before_scoring(self):
        docs = load_documents()
        for identity, excluded in (("alice","bob-progress"),("bob","alice-progress")):
            hits = vector_search(docs,identity,"Bob progress",10)
            self.assertTrue(hits)
            self.assertNotIn(excluded,{c.doc_id for _,c in hits})
        self.assertEqual(vector_search(docs,"alice","Course A certificate rule",1)[0][1].version,2)

    def test_same_id_changed_text_cannot_reuse_vector(self):
        docs = tuple(replace(d,paragraphs=(d.paragraphs[0].replace("80","81"),)) if
                     d.doc_id=="course-a-policy" and d.active else d for d in load_documents())
        self.assertEqual(vector_search(docs,"alice","Course A certificate rule",1),())
