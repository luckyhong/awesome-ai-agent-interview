#!/usr/bin/env python3
"""Mechanical checks for bilingual lessons on the current quality gate.

These checks establish file/metadata integrity, not translation quality,
factual accuracy, or whether a reader can answer the interview questions.
"""
from pathlib import Path
import json
import re

from validate_format import parse_frontmatter

ROOT = Path(__file__).resolve().parent.parent

PILOT = {
    "03-agent-fundamentals/07-what-is-an-agent.md": None,
    "03-agent-fundamentals/02-agent-loop-state-machine.md": "agt-002-agent-loop",
    "05-tool-use-function-calling/01-function-calling-mechanism.md": "tol-001-function-calling",
    "07-rag/01-rag-pipeline-overview.md": "rag-001-pipeline",
    "11-evaluation-observability/01-how-to-evaluate-agents.md": "evl-001-three-layers",
}


CORE_CHAPTERS = {
    "03-agent-fundamentals/01-react-vs-plan-and-execute.md": "agt-001-react-vs-plan",
    "03-agent-fundamentals/03-reflexion-self-critique.md": "agt-003-reflexion",
    "03-agent-fundamentals/04-agent-vs-workflow.md": "agt-004-workflow-boundary",
    "03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md": "agt-006-loop-guards",
    "03-agent-fundamentals/08-intent-recognition-and-routing.md": "agt-008-intent-routing",
    "05-tool-use-function-calling/02-tool-schema-design.md": "tol-002-schema",
    "05-tool-use-function-calling/03-too-many-tools.md": None,
    "05-tool-use-function-calling/04-error-retry-fallback.md": None,
    "05-tool-use-function-calling/05-async-long-running-tools.md": "tol-005-durable-job",
}
KNOWLEDGE_CHAPTERS = {
    "04-agent-memory/01-memory-hierarchy.md": "mem-001-hierarchy",
    "04-agent-memory/02-vector-vs-structured-memory.md": None,
    "04-agent-memory/03-memory-forgetting-compression.md": "mem-003-lifecycle",
    "04-agent-memory/04-multi-turn-history-management.md": None,
    "04-agent-memory/05-user-personalization-memory.md": "mem-005-write-conflict",
    "07-rag/02-chunking-strategies.md": None,
    "07-rag/03-hybrid-search.md": "rag-003-hybrid",
    "07-rag/04-reranking.md": None,
    "07-rag/05-agentic-rag.md": "rag-005-agentic",
    "07-rag/06-rag-troubleshooting.md": "rag-006-bisect",
    "12-vector-db-embedding/01-vector-db-selection.md": "vdb-001-selection",
    "12-vector-db-embedding/02-embedding-model-selection.md": None,
    "12-vector-db-embedding/03-ann-hnsw.md": "vdb-003-hnsw",
    "12-vector-db-embedding/04-similarity-metrics.md": None,
    "12-vector-db-embedding/05-index-incremental-update.md": "vdb-005-version-switch",
}
RELIABILITY_CHAPTERS = {
    "10-context-engineering/01-context-vs-prompt-engineering.md": None,
    "10-context-engineering/02-context-window-management.md": "ctx-002-compression",
    "10-context-engineering/03-just-in-time-context.md": None,
    "10-context-engineering/04-context-level-injection-defense.md": None,
    "10-context-engineering/05-instruction-drift.md": None,
    "10-context-engineering/06-prompt-caching.md": "ctx-006-cache-hit",
    "11-evaluation-observability/02-llm-as-judge-pitfalls.md": None,
    "11-evaluation-observability/03-tracing-observability.md": "evl-003-trace",
    "11-evaluation-observability/04-traditional-nlp-metrics.md": None,
    "11-evaluation-observability/05-rag-evaluation.md": "evl-005-rag-metrics",
    "15-safety-security/01-prompt-injection-taxonomy.md": "sec-001-injection-path",
    "15-safety-security/02-excessive-agency-least-privilege.md": "sec-002-authority",
    "15-safety-security/03-jailbreak-defense.md": None,
    "15-safety-security/04-content-moderation.md": None,
    "15-safety-security/05-data-privacy.md": None,
    "15-safety-security/06-guardrails.md": "sec-006-guardrails",
}
INTEGRATION_CHAPTERS = {
    '08-mcp-protocol/01-what-is-mcp.md': None,
    '08-mcp-protocol/02-mcp-architecture.md': 'mcp-002-architecture',
    '08-mcp-protocol/03-mcp-vs-function-calling.md': 'mcp-003-vs-function-calling',
    '08-mcp-protocol/04-mcp-security-risks.md': None,
    '08-mcp-protocol/05-build-mcp-server.md': None,
    '06-multi-agent-systems/01-multi-agent-architecture-patterns.md': 'mas-001-supervisor',
    '06-multi-agent-systems/02-when-to-use-multi-agent.md': None,
    '06-multi-agent-systems/03-common-failure-modes.md': 'mas-003-failure-spread',
    '06-multi-agent-systems/04-agent-communication.md': None,
    '06-multi-agent-systems/05-a2a-protocol.md': 'mas-005-a2a-vs-mcp',
    '09-agent-frameworks/01-langgraph-core-concepts.md': None,
    '09-agent-frameworks/02-framework-comparison.md': None,
    '09-agent-frameworks/03-openai-agents-sdk.md': None,
    '09-agent-frameworks/04-build-vs-use-framework.md': None,
    '09-agent-frameworks/05-langchain-vs-llamaindex.md': None,
    '09-agent-frameworks/06-agent-skills.md': 'frm-006-skills',
    '09-agent-frameworks/07-java-go-agent-frameworks.md': 'frm-007-java-go-frameworks',
}
SYSTEM_CHAPTERS = {
    '14-system-design/01-design-customer-service-agent.md': 'sys-001-service-routing',
    '14-system-design/02-design-coding-agent.md': 'sys-002-coding-sandbox',
    '14-system-design/03-design-enterprise-knowledge-qa.md': 'sys-003-enterprise-rag',
    '14-system-design/04-cost-and-latency-optimization.md': None,
    '14-system-design/05-high-concurrency-llm-service.md': 'sys-005-capacity',
    '14-system-design/06-design-computer-use-agent.md': 'sys-006-computer-use',
    '17-backend-foundations/01-http-and-api-design.md': None,
    '17-backend-foundations/02-auth-and-security-basics.md': None,
    '17-backend-foundations/03-database-and-indexes.md': None,
    '17-backend-foundations/04-cache-and-redis.md': None,
    '17-backend-foundations/05-message-queue-and-async.md': 'bke-005-outbox',
    '17-backend-foundations/06-concurrency-and-rate-limit.md': None,
    '17-backend-foundations/07-deployment-and-docker.md': None,
    '17-backend-foundations/08-observability-logs-metrics-traces.md': None,
    '17-backend-foundations/09-websocket-and-streaming.md': None,
    '17-backend-foundations/10-file-and-object-storage.md': None,
    '17-backend-foundations/11-cost-and-capacity-basics.md': None,
    '17-backend-foundations/12-backend-system-design-drill.md': 'bke-012-task-platform',
}
MODEL_CHAPTERS = {
    '01-llm-fundamentals/01-self-attention-mechanism.md': 'llm-001-attention',
    '01-llm-fundamentals/02-sampling-parameters.md': None,
    '01-llm-fundamentals/03-context-window-and-long-text.md': 'llm-003-context-window',
    '01-llm-fundamentals/04-tokenization-bpe.md': None,
    '01-llm-fundamentals/05-pretrain-sft-alignment.md': 'llm-005-training',
    '01-llm-fundamentals/06-hallucination.md': None,
    '01-llm-fundamentals/07-quantization.md': None,
    '01-llm-fundamentals/08-kv-cache.md': 'llm-008-kv-cache',
    '02-prompt-engineering/01-chain-of-thought.md': None,
    '02-prompt-engineering/02-few-shot-vs-zero-shot.md': None,
    '02-prompt-engineering/03-structured-output.md': 'prm-003-validation',
    '02-prompt-engineering/04-system-prompt-design.md': None,
    '02-prompt-engineering/05-self-consistency.md': None,
    '02-prompt-engineering/06-prompt-iteration-workflow.md': 'prm-006-evaluation',
    '13-fine-tuning-alignment/01-when-to-fine-tune.md': 'ftn-001-when-to-finetune',
    '13-fine-tuning-alignment/02-rlhf-vs-dpo.md': 'ftn-002-preference',
    '13-fine-tuning-alignment/03-lora.md': 'ftn-003-lora',
    '13-fine-tuning-alignment/04-full-finetune-vs-lora-vs-qlora.md': None,
    '13-fine-tuning-alignment/05-catastrophic-forgetting.md': None,
}
INTERVIEW_CHAPTERS = {
    '16-coding-challenges/01-minimal-react-loop.md': None,
    '16-coding-challenges/02-tool-call-validator.md': None,
    '16-coding-challenges/03-minimal-rag-pipeline.md': None,
    '16-coding-challenges/04-conversation-history-trimming.md': 'cod-004-budget',
    '16-coding-challenges/05-llm-api-retry-wrapper.md': None,
    '18-transition/01-ios-to-ai.md': None,
    '18-transition/02-frontend-to-ai.md': None,
    '18-transition/03-backend-to-agent.md': None,
    '18-transition/04-qa-to-eval.md': None,
    '18-transition/05-sre-to-ai-platform.md': None,
    '18-transition/06-data-to-agent.md': None,
    '18-transition/07-transition-narrative.md': None,
    '18-transition/08-resume-evidence-chain.md': None,
    '19-verification/01-project-deep-dive.md': None,
    '19-verification/02-failure-narrative.md': None,
    '19-verification/03-metrics-verification.md': 'ver-003-metrics',
    '19-verification/04-mock-interview-protocol.md': None,
    '19-verification/05-live-coding-with-ai.md': None,
    '19-verification/06-system-design-defense.md': None,
    '19-verification/07-offer-and-negotiation-basics.md': None,
    '19-verification/08-ai-coding-tools-daily.md': 'ver-008-ai-coding-daily',
    '20-role-tracks/01-fde-discovery.md': None,
    '20-role-tracks/02-fde-delivery.md': None,
    '20-role-tracks/03-on-device-llm.md': 'dev-001-memory',
    '20-role-tracks/04-on-device-privacy.md': None,
    '20-role-tracks/05-model-gateway.md': 'plt-001-quota',
    '20-role-tracks/06-inference-optimization.md': None,
}
BILINGUAL = {**PILOT, **CORE_CHAPTERS, **KNOWLEDGE_CHAPTERS, **RELIABILITY_CHAPTERS, **INTEGRATION_CHAPTERS, **SYSTEM_CHAPTERS, **MODEL_CHAPTERS, **INTERVIEW_CHAPTERS}
CHAPTER_DIRS = ("03-agent-fundamentals", "05-tool-use-function-calling",
                "04-agent-memory", "07-rag", "12-vector-db-embedding",
                "10-context-engineering", "11-evaluation-observability", "15-safety-security",
                "06-multi-agent-systems", "08-mcp-protocol", "09-agent-frameworks",
                "14-system-design", "17-backend-foundations",
                "01-llm-fundamentals", "02-prompt-engineering", "13-fine-tuning-alignment",
                "16-coding-challenges", "18-transition", "19-verification", "20-role-tracks")


def check_coverage(root):
    errors = []
    # The complete question bank is now gated, including a newly added chapter.
    for tree in ("questions", "questions-en"):
        actual = {p.name for p in (root / tree).iterdir()
                  if p.is_dir() and any(p.glob("[0-9]*.md"))}
        if actual - set(CHAPTER_DIRS):
            errors.append(f"{tree}: uncovered chapters {sorted(actual - set(CHAPTER_DIRS))}")
    for folder in CHAPTER_DIRS:
        zh = {p.relative_to(root / "questions").as_posix() for p in (root / "questions" / folder).glob("*.md") if p.name != "README.md"}
        en = {p.relative_to(root / "questions-en").as_posix() for p in (root / "questions-en" / folder).glob("*.md") if p.name != "README.md"}
        required = {rel for rel in BILINGUAL if rel.startswith(folder + "/")}
        if zh != required or en != required:
            errors.append(f"{folder}: bilingual gate must cover every question; zh={len(zh)} en={len(en)} expected={len(required)}")
    return errors


def check(root=ROOT):
    errors = check_coverage(root)
    for rel, diagram in BILINGUAL.items():
        paths = [root / "questions" / rel, root / "questions-en" / rel]
        if not all(p.is_file() for p in paths):
            errors.append(f"{rel}: missing Chinese or English question")
            continue
        zh, en = (p.read_text(encoding="utf-8") for p in paths)
        fm_zh, fm_en = parse_frontmatter(zh), parse_frontmatter(en)
        if not fm_zh or not fm_en:
            errors.append(f"{rel}: missing metadata")
            continue
        for field in ("id", "difficulty", "evidence_level", "verified_at", "half_life_days",
                      "lab", "asked_in_interviews", "china_hot"):
            if fm_zh.get(field) != fm_en.get(field):
                errors.append(f"{rel}: language metadata mismatch at {field}")
        if fm_en.get("source") != f"questions/{rel}":
            errors.append(f"{rel}: English source path mismatch")
        for heading in ("30-second answer", "Principle", "Follow-ups", "Common pitfalls",
                        "Evidence and sources", "Pass criteria"):
            if not re.search(r"^## " + re.escape(heading) + r"$", en, re.M):
                errors.append(f"{rel}: missing English heading {heading}")
        if fm_zh.get("lab") and ("## 可运行 Lab" not in zh or "## Runnable Lab" not in en):
            errors.append(f"{rel}: missing runnable lab section")
        for lang, path, text in zip(("zh", "en"), paths, (zh, en)):
            for level in ("L1", "L2", "L3"):
                if not re.search(r"\*\*" + level + r"\s*[(（]", text):
                    errors.append(f"{rel}: missing {lang} {level}")
            if fm_zh.get("lab") and not (root / fm_zh["lab"]).is_file():
                errors.append(f"{rel}: missing lab file")
            # A simple check for actual Markdown links, excluding fenced code.
            prose = re.sub(r"(?ms)^\x60\x60\x60.*?^\x60\x60\x60[^\n]*", "", text)
            for raw in re.findall(r"\]\(([^)\s]+)\)", prose):
                target = raw.split("#", 1)[0]
                if target and not re.match(r"^[\w-]+:", target) and not (path.parent / target).exists():
                    errors.append(f"{rel}: broken {lang} path {target}")
            if diagram:
                directory = root / "assets/diagrams" / ("en" if lang == "en" else "")
                for suffix in (".png", ".excalidraw"):
                    asset = directory / (diagram + suffix)
                    if not asset.is_file() or asset.name not in text:
                        errors.append(f"{rel}: missing {lang} {suffix} link or file")
                source = directory / (diagram + ".excalidraw")
                if source.is_file():
                    try:
                        payload = json.loads(source.read_text(encoding="utf-8"))
                        if payload.get("type") != "excalidraw" or not payload.get("elements"):
                            errors.append(f"{rel}: invalid {lang} diagram source")
                    except ValueError:
                        errors.append(f"{rel}: malformed {lang} diagram source")
                expected = f"../../assets/diagrams/{'en/' if lang == 'en' else ''}{diagram}.png"
                if expected not in text or expected.replace(".png", ".excalidraw") not in text:
                    errors.append(f"{rel}: wrong {lang} diagram locale")
    return errors


if __name__ == "__main__":
    problems = check()
    if problems:
        print("\n".join(problems))
        raise SystemExit(1)
    print(f"Bilingual integrity checks passed ({len(BILINGUAL)} Chinese/English pairs; all twenty chapters fully covered).")
