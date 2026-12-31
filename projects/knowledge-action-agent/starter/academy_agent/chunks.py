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
    raise NotImplementedError("TODO: chunk_documents")
