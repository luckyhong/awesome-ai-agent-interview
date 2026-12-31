"""D07: exact character offsets into an immutable document version."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    doc_id: str
    version: int
    paragraph: int
    start: int
    end: int
    text: str

    @property
    def id(self):
        return f"{self.doc_id}@{self.version}:{self.paragraph}:{self.start}-{self.end}"


def chunk_documents(documents, size=160, overlap=24):
    if type(size) is not int or type(overlap) is not int or not 1 <= size <= 2000 or not 0 <= overlap < size:
        raise ValueError("invalid chunk size/overlap")
    chunks = []
    for doc in documents:
        for number, paragraph in enumerate(doc.paragraphs):
            if not paragraph.strip():
                continue
            start = 0
            while start < len(paragraph):
                end = min(len(paragraph), start + size)
                chunks.append(Chunk(doc.doc_id, doc.version, number, start, end, paragraph[start:end]))
                if end == len(paragraph):
                    break
                start = end - overlap
    return tuple(chunks)
