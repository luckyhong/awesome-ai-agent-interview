"""Lab: 玩具分词。英文按单词，中文按字，用来看「同样意思，中文往往更碎」。

这不是任何一家的真实 tokenizer，只演示计数口径不同。
python3 lab.py
"""
import re


def toy_tokens(text):
    parts = re.findall(r"[A-Za-z]+|[\u4e00-\u9fff]|[0-9]+", text)
    return parts


EN = "refund within thirty days"
ZH = "签收后三十天内可以退款"


if __name__ == "__main__":
    print("英文", len(toy_tokens(EN)), toy_tokens(EN))
    print("中文", len(toy_tokens(ZH)), toy_tokens(ZH))
