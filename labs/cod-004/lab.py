"""Lab: 对话历史按轮裁剪。token 计数用字符数代替，只演示取舍。

python3 lab.py
"""


def trim_history(messages, max_tokens, count_tokens=len, keep_recent_pairs=1):
    system = [m for m in messages if m["role"] == "system"]
    chat = [m for m in messages if m["role"] != "system"]
    budget = max_tokens - sum(count_tokens(m["content"]) for m in system)
    pairs, i = [], 0
    while i < len(chat):
        if i + 1 < len(chat) and chat[i]["role"] == "user" and chat[i + 1]["role"] == "assistant":
            pairs.append([chat[i], chat[i + 1]])
            i += 2
        else:
            pairs.append([chat[i]])
            i += 1
    kept, used = [], 0
    for idx, pair in enumerate(reversed(pairs)):
        cost = sum(count_tokens(m["content"]) for m in pair)
        if used + cost > budget and idx >= keep_recent_pairs:
            break
        kept.append(pair)
        used += cost
    kept.reverse()
    return system + [m for pair in kept for m in pair]


if __name__ == "__main__":
    history = [{"role": "system", "content": "SYS"}]
    for n in range(4):
        history.append({"role": "user", "content": f"问{n}"})
        history.append({"role": "assistant", "content": f"答{n}"})
    kept = trim_history(history, max_tokens=12)
    print([m["content"] for m in kept])
