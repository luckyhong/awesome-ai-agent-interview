import unittest
from academy_agent.documents import Document,load_documents
from academy_agent.lexical import lexical_search


class D08Tests(unittest.TestCase):
    def test_bilingual_hits_and_irrelevance(self):
        docs = load_documents()
        for query in ("certificate rule","证书规则"):
            self.assertTrue(lexical_search(docs,"alice",query))
        self.assertEqual(lexical_search(docs,"alice","weather forecast"),())
        for _, c in lexical_search(docs,"alice","Bob progress 70",k=10):
            self.assertNotIn(c.doc_id,{"bob-progress"})
            self.assertFalse(c.doc_id=="course-a-policy" and c.version==1)

    def test_filter_before_top_k_and_stable_tie(self):
        docs = (Document("a-private",1,True,"bob",("token",)),
                Document("b-old",1,False,"public",("token",)),
                Document("z",1,True,"public",("token",)),
                Document("m",1,True,"public",("token",)))
        for corpus in (docs,tuple(reversed(docs))):
            self.assertEqual(lexical_search(corpus,"alice","token",1)[0][1].doc_id,"m")
        with self.assertRaises(ValueError):
            lexical_search(docs,"alice","token",0)
