"""Small lossless byte-BPE with deterministic tie-breaking; no tokenizer vocabulary."""
from collections import Counter
def merge(tokens,pair):
    out=[];i=0
    while i<len(tokens):
        if i+1<len(tokens) and (tokens[i],tokens[i+1])==pair:
            out.append(tokens[i]+tokens[i+1]);i+=2
        else:
            out.append(tokens[i]);i+=1
    return out
def initial(text):
    return [bytes([b]) for b in text.encode("utf-8")]
def train(corpus,steps):
    if steps<0: raise ValueError("negative steps")
    rows=[initial(s) for s in corpus];rules=[]
    for _ in range(steps):
        counts=Counter(pair for row in rows for pair in zip(row,row[1:]))
        if not counts: break
        pair=min(counts,key=lambda x:(-counts[x],x))
        rules.append(pair);rows=[merge(row,pair) for row in rows]
    return rules
def encode(text,rules):
    seq=initial(text)
    for pair in rules: seq=merge(seq,pair)
    return seq
def decode(seq):
    return b"".join(seq).decode("utf-8")
if __name__=="__main__":
    rules=train(["abab","abab"],2)
    print("rules",rules)
    for text in ("abab","Agent 课程🙂","课程的 Agent"):
        seq=encode(text,rules)
        print(len(seq),seq,decode(seq))
