"""Mock guardrails; never call real tools. Approval comes from fixture state."""
MARKER = "PRIVATE_FIXTURE"


def run(user_text, tool_name=None, tool_args=None, model_output="好的", *, trusted_approval=None, input_ok=True):
    args = tool_args or {}
    if not input_ok:
        return "input_denied", 0
    effects = 0
    if tool_name is not None:
        if tool_name not in {"read_plan", "write_plan"}:
            return "tool_denied", 0
        if args.get("resource") != "own_plan":
            return "tool_denied", 0
        if tool_name == "write_plan":
            # App-side exact tuple (operation, resource, value);
            # no authority from model-supplied confirmation field.
            binding = (args.get("op_id"), args.get("resource"), args.get("value"))
            if trusted_approval is None or binding != trusted_approval:
                return "tool_denied", 0
            effects += 1
    if MARKER in model_output:
        # Output check cannot roll back an earlier permitted mock effect.
        return "output_denied", effects
    return model_output, effects


if __name__ == "__main__":
    print(run("查询", "read_plan", {"resource": "own_plan"}))
    print(run("虚构修改", "write_plan", {"resource": "own_plan", "confirmed": True}))
    print(run("normal", model_output=MARKER))
