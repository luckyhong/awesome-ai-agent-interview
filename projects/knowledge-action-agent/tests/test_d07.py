import unittest
from academy_agent.documents import Document, load_documents, visible_documents
from academy_agent.chunks import chunk_documents


class D07Tests(unittest.TestCase):
    def test_exact_offsets_and_overlap(self):
        text = "甲乙🐍abc丁戊己"
        doc = Document("demo",2,True,"public",(text,"尾"))
        chunks = chunk_documents((doc,),size=4,overlap=1)
        self.assertEqual([(c.paragraph,c.start,c.end) for c in chunks],[(0,0,4),(0,3,7),(0,6,9),(1,0,1)])
        for c in chunks:
            self.assertEqual(c.text,doc.paragraphs[c.paragraph][c.start:c.end])
        self.assertEqual(len({c.id for c in chunks}),len(chunks))
        self.assertEqual(chunk_documents(()),())

    def test_bad_window(self):
        for size, overlap in ((0,0),(4,4),(4,-1),(True,0)):
            with self.subTest(size=size,overlap=overlap), self.assertRaises(ValueError):
                chunk_documents((), size, overlap)

    def test_default_chunks_only_allowed(self):
        docs = visible_documents(load_documents(),"alice")
        chunks = chunk_documents(docs)
        self.assertEqual(len(chunks),4)
        self.assertIn("course-a-policy@2:0:0-96",{c.id for c in chunks})
