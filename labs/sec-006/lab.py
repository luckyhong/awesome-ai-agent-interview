"""Mock guardrails; never call real tools. Approval comes from fixture state."""
MARKER = "PRIVATE_FIXTURE"


def run(user_text, tool_name=None, tool_args=None, model_output="好的", *, trusted_approval=None, input_ok=True):
    args = {} if tool_args is None else tool_args
    if not input_ok:
        return "input_denied", 0
    effects = 0
    if tool_name is not None:
        if not isinstance(tool_name, str) or tool_name not in {"read_plan", "write_plan"} or not isinstance(args, dict):
            return "tool_denied", 0
        if args.get("resource") != "own_plan":
            return "tool_denied", 0
        if tool_name == "write_plan":
            # App-side exact tuple (operation, resource, value);
            # no authority from model-supplied confirmation field.
            if (set(args) != {"op_id", "resource", "value"}
                    or not isinstance(args["op_id"], str) or not args["op_id"]
                    or type(args["value"]) is not int):
                return "tool_denied", 0
            binding = (args["op_id"], args["resource"], args["value"])
            if (not isinstance(trusted_approval, tuple) or len(trusted_approval) != 3
                    or type(trusted_approval[2]) is not int or binding != trusted_approval):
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
