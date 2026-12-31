"""Lab: 对话历史按轮裁剪。token 计数用字符数代替，只演示取舍。

python3 lab.py
"""


def trim_history(messages, max_tokens, count_tokens=len, keep_recent_pairs=1):
    if type(max_tokens) is not int or max_tokens < 0 or type(keep_recent_pairs) is not int or keep_recent_pairs < 0:
        raise ValueError("invalid budget or minimum")
    if any(m["role"] not in {"system", "user", "assistant"} or not isinstance(m["content"], str) for m in messages):
        raise ValueError("only text system/user/assistant supported")
    if any(m["role"] == "system" for m in messages[1:] ) or (messages and messages[0]["role"] == "assistant"):
        raise ValueError("invalid message ordering")
    def cost(m):
        n = count_tokens(m["content"])
        if type(n) is not int or n < 0:
            raise ValueError("invalid count")
        return n
    system = [m for m in messages if m["role"] == "system"]
    chat = [m for m in messages if m["role"] != "system"]
    budget = max_tokens - sum(cost(m) for m in system)
    if budget < 0:
        raise ValueError("system exceeds budget")
    pairs, i = [], 0
    while i < len(chat):
        if i + 1 < len(chat) and chat[i]["role"] == "user" and chat[i + 1]["role"] == "assistant":
            pairs.append([chat[i], chat[i + 1]])
            i += 2
        elif chat[i]["role"] == "user" and i == len(chat) - 1:
            pairs.append([chat[i]])
            i += 1
        else:
            raise ValueError("invalid turn")
    kept, used = [], 0
    for idx, pair in enumerate(reversed(pairs)):
        size = sum(cost(m) for m in pair)
        if used + size > budget:
            if idx < keep_recent_pairs:
                raise ValueError("required recent turn exceeds budget")
            break
        kept.append(pair)
        used += size
    kept.reverse()
    return system + [m for pair in kept for m in pair]


if __name__ == "__main__":
    history = [{"role": "system", "content": "SYS"}]
    for n in range(4):
        history.append({"role": "user", "content": f"问{n}"})
        history.append({"role": "assistant", "content": f"答{n}"})
    kept = trim_history(history, max_tokens=12)
    print([m["content"] for m in kept])
