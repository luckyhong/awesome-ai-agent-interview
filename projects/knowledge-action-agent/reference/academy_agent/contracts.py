"""D01: the application owns this result, never the model."""
from dataclasses import dataclass, asdict

MAX_QUESTION = 500
MAX_TEXT = 500
MAX_RESPONSE_BYTES = 4096

MESSAGES = {
    "invalid_input": "Question must contain 1–500 characters and not be blank.",
    "invalid_command": "Invalid command. Run python -m academy_agent --help.",
    "invalid_response": "The model response did not meet the contract.",
    "model_error": "The model call failed.",
    "timeout_unknown": "Request timed out; execution and charges are unknown.",
    "network_unknown": "Network failure; execution and charges are unknown.",
    "rate_limited": "The provider rejected the request due to rate limiting.",
    "provider_error": "The provider rejected or could not complete the request.",
    "model_refusal": "The model refused or could not provide an answer.",
    "configuration": "Live configuration is missing or invalid.",
    "budget_exhausted": "No request attempts remain.",
    "not_implemented": "Exercise not implemented yet.",
}


@dataclass(frozen=True)
class Result:
    status: str
    message: str
    mode: str = "fixture"
    verified: bool = False
    attempts: int = 0
    error_code: str | None = None
    usage: dict[str, int] | None = None

    def to_dict(self):
        return asdict(self)

    @property
    def exit_code(self):
        if self.status != "error":
            return 0
        return 2 if self.error_code in {"invalid_input", "invalid_command"} else 1


def error(code, mode="fixture", attempts=0, usage=None):
    # Error messages and codes are allowlisted. Never stringify an exception.
    if not isinstance(code, str) or code not in MESSAGES:
        code = "model_error"
    return Result("error", MESSAGES[code], mode, False, attempts, code, usage)


def validate_question(question):
    """Return a valid question, preserving its exact Unicode text."""
    if not isinstance(question, str) or not question.strip() or len(question) > MAX_QUESTION:
        raise ValueError("invalid_input")
    try:
        question.encode("utf-8")
    except UnicodeError as exc:
        raise ValueError("invalid_input") from exc
    return question


def echo(question):
    try:
        question = validate_question(question)
    except ValueError:
        return error("invalid_input")
    return Result("echo", question)


def safe_display(text):
    # Untrusted model text must not issue terminal control sequences.
    return "".join(c if c.isprintable() or c == "\n" else f"\\u{ord(c):04x}" for c in text)
