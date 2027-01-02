# Week two · Give answers a source

[中文](WEEK2.md) · [Week one](START.en.md) · [Roadmap](CURRICULUM.en.md)

You have a model interface, validation and an evaluation gate. Now move from what a model might know to what the application can actually find. Work through each retrieval layer with a tiny synthetic corpus before reaching for a vector database or framework.

| Unit | Build today | What you can demonstrate |
| --- | --- | --- |
| [D06](curriculum/D06.en.md) | Versioned documents | Exclude inactive and invisible material |
| [D07](curriculum/D07.en.md) | Chunks and source offsets | Locate each quote in its document version |
| [D08](curriculum/D08.en.md) | Lexical ranking | Observe hits, misranking and no hits |
| [D09](curriculum/D09.en.md) | Fixed-vector comparison | Cosine, ranking, misses and false hits |
| [D10](curriculum/D10.en.md) | Citations, abstention and evaluation | Quote complete evidence; abstain without it |

This is a retrieval and extractive citation baseline, not a complete generative RAG system. Week one's model commands still work, but no evidence is passed to the model for generation yet. There are no real embeddings, online services, business tools or production authentication. The CLI uses the fictional identity Alice; query text cannot switch it. Local synthetic files are not confidential from users with filesystem access.


<div align="center">

![Second-week actual architecture: authorized current documents, independent search and scoped quotation](diagrams/week-two.en.svg)

</div>

## Continue your own workspace

Run `python check.py D05` in your learning workspace. Commit or back up your work. Update the course repository to a version containing week two, then run from the course directory:

```bash
python course.py upgrade ../../../my-academy-agent
```

Both Git and ZIP readers can follow the [upgrade instructions](START.en.md#continuing-each-week); point the command at the existing learner workspace.

Substitute your actual learning directory. The upgrade adds new TODO modules, tests and synthetic fixtures, replacing only the original checker. Conflicting custom files are not overwritten. It does not modify earlier application code or progress.md. A repeat refuses edited new files; do not erase your work. In D06 you will check the stage limit in `cli.py` yourself. Continue your existing study log.

The first D06 check should fail. Finish the TODOs before advancing, just as in week one. Do not copy the entire reference workspace and claim independent completion.

## Reference run

To inspect the final week-two behavior, generate a separate reference workspace from the course directory:

```bash
python course.py checkpoint D10 ../../../academy-reference-w2
cd ../../../academy-reference-w2
python -m academy_agent.knowledge documents
python -m academy_agent.knowledge search "Course B certificate rule" --k 1
python -m academy_agent.knowledge search "Course B credential" --method fixed-vector --k 1
python -m academy_agent.knowledge answer "课程 B 证书规则"
python -m academy_agent.knowledge evaluate --k 1
python check.py D10
```

`search` shows candidates before task-specific intent scoping; `answer` only handles one course's certificate rule and quotes a complete current paragraph. Retrieval scores are not factual confidence, and another student's progress cannot establish eligibility.

Bring one retrieval failure, a before/after comparison and your own sketch of the pipeline to the weekly review. The [verification record](VERIFICATION-W2.en.md) reports maintainer execution, not independent learner outcomes.

After D10 passes, continue in the same workspace to [week three: read-only Agent loop](WEEK3.en.md).
