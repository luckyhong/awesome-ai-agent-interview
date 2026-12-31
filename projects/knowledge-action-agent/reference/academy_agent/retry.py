"""D04: bounded transport attempts, not a guarantee of cost or completion."""
import math
from .models import ModelFailure, RawReply


def invoke(model, question, *, budget, timeout, wait):
    """Return (reply, failure code, attempt count).

    Only a positively identified rejected request with an allowed Retry-After
    may retry. The timeout is a per-transport I/O limit, not a wall-clock SLA.
    """
    if type(budget) is not int or not 0 <= budget <= 2:
        return None, "configuration", 0
    if type(timeout) not in (int, float) or not 0 < timeout <= 30 or not math.isfinite(timeout):
        return None, "configuration", 0
    if budget == 0:
        return None, "budget_exhausted", 0

    for attempts in range(1, budget + 1):
        try:
            reply = model.complete(question, timeout)
            if not isinstance(reply, RawReply):
                return None, "invalid_response", attempts
            return reply, None, attempts
        except ModelFailure as exc:
            # Only our typed failure may carry retry authorization.
            if exc.attempted is False:
                return None, exc.code, attempts - 1
            delay = exc.retry_after
            retryable = (exc.code == "rate_limited" and
                         type(delay) in (int, float) and
                         0 <= delay <= 2 and math.isfinite(delay))
            if retryable and attempts < budget:
                try:
                    wait(delay)
                except Exception:
                    return None, "model_error", attempts
                continue
            return None, ("budget_exhausted" if retryable else exc.code), attempts
        except TimeoutError:
            return None, "timeout_unknown", attempts
        except OSError:
            return None, "network_unknown", attempts
        except Exception:
            return None, "model_error", attempts
    raise AssertionError("unreachable")
