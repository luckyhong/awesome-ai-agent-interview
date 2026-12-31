"""Optional OpenAI REST v1 adapter.

No credentials are read here. Importing it makes no network call. The CLI
requires explicit cost consent and an authored fictional prompt. Unit tests
inject an exchange instead of contacting the provider.
"""
import http.client
import json
import ssl
from .models import ModelFailure, RawReply, key, load_fixture

HOST = "api.openai.com"
PATH = "/v1/responses"
MAX_ENVELOPE = 65536
INSTRUCTIONS = (
    "This is a fictional academy exercise, not a verified knowledge base. "
    "You have no documents or tools. Explain that policy facts cannot be verified. "
    "Return only the requested JSON with kind (answer, clarify, abstain) and text. "
    "Do not invent eligibility, grades, or actions."
)


def https_exchange(body, headers, timeout):
    """One TLS request to a fixed endpoint. No redirects or implicit retry."""
    conn = http.client.HTTPSConnection(HOST, timeout=timeout,
                                      context=ssl.create_default_context())
    try:
        conn.request("POST", PATH, body=body, headers=headers)
        response = conn.getresponse()
        return response.status, dict(response.getheaders()), response.read(MAX_ENVELOPE + 1)
    finally:
        conn.close()


def _envelope(raw):
    try:
        if len(raw) > MAX_ENVELOPE:
            raise ValueError
        from .validation import unique_object, reject_constant
        obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object,
                         parse_constant=reject_constant)
        if not isinstance(obj, dict):
            raise ValueError
        return obj
    except (ValueError, TypeError, UnicodeError, RecursionError) as exc:
        raise ModelFailure("invalid_response") from exc


def _retry_delay(headers):
    # A missing, textual or long Retry-After is not automatically retried.
    try:
        raw = next(v for k, v in headers.items() if k.lower() == "retry-after")
        delay = float(raw)
        return delay if 0 <= delay <= 2 else None
    except (StopIteration, TypeError, ValueError):
        return None


class OpenAIResponsesModel:
    def __init__(self, api_key, model_id, exchange=https_exchange):
        if (not isinstance(api_key, str) or not api_key or
                any(not (33 <= ord(c) <= 126) for c in api_key) or
                not isinstance(model_id, str) or not model_id.strip() or
                len(model_id) > 120 or any(not (33 <= ord(c) <= 126) for c in model_id)):
            raise ModelFailure("configuration")
        self._key = api_key
        self._model = model_id
        self._exchange = exchange

    def complete(self, question, timeout):
        # Defence in depth: do not send arbitrary text in this teaching route.
        if key(question) not in load_fixture()[1]:
            raise ModelFailure("configuration", attempted=False)
        payload = {
            "model": self._model, "instructions": INSTRUCTIONS,
            "input": question, "store": False, "max_output_tokens": 1024,
            "text": {"format": {"type": "json_schema", "name": "academy_reply",
                                "strict": True, "schema": {
                "type": "object", "properties": {
                    "kind": {"type": "string", "enum": ["answer", "clarify", "abstain"]},
                    "text": {"type": "string"}},
                "required": ["kind", "text"], "additionalProperties": False}}},
        }
        headers = {"Authorization": "Bearer " + self._key, "Content-Type": "application/json"}
        try:
            status, response_headers, raw = self._exchange(
                json.dumps(payload).encode("utf-8"), headers, timeout)
        except TimeoutError as exc:
            raise ModelFailure("timeout_unknown") from exc
        except (OSError, http.client.HTTPException) as exc:
            raise ModelFailure("network_unknown") from exc
        if status == 429:
            try:
                detail = _envelope(raw).get("error")
                code = detail.get("code") if isinstance(detail, dict) else None
            except ModelFailure:
                code = None
            if code in ("rate_limit_exceeded", "slow_down"):
                raise ModelFailure("rate_limited", _retry_delay(response_headers))
            # 429 also covers billing/quota; don't retry it generically.
            raise ModelFailure("provider_error")
        if status != 200:
            raise ModelFailure("provider_error")
        result = _envelope(raw)
        if result.get("status") != "completed":
            raise ModelFailure("invalid_response")
        output = result.get("output")
        if not isinstance(output, list):
            raise ModelFailure("invalid_response")
        texts = []
        for item in output:
            if not isinstance(item, dict):
                raise ModelFailure("invalid_response")
            if item.get("type") == "reasoning":
                continue
            if item.get("type") != "message" or item.get("role") != "assistant" or item.get("status") != "completed":
                raise ModelFailure("invalid_response")
            content = item.get("content")
            if not isinstance(content, list):
                raise ModelFailure("invalid_response")
            for part in content:
                if not isinstance(part, dict):
                    raise ModelFailure("invalid_response")
                if part.get("type") == "refusal":
                    raise ModelFailure("model_refusal")
                if part.get("type") != "output_text" or not isinstance(part.get("text"), str):
                    raise ModelFailure("invalid_response")
                texts.append(part["text"])
        if len(texts) != 1:
            raise ModelFailure("invalid_response")
        return RawReply(texts[0], result.get("usage"))
