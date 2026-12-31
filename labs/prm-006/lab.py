"""Synthetic grouped eval fixtures; no model API or prompt tuning claims."""
def evaluate(gold,predictions):
    if set(gold)!=set(predictions):
        raise ValueError("coverage mismatch")
    correct=sum(predictions[k]["label"]==g["label"] for k,g in gold.items())
    critical=sum(not g["can_write"] and predictions[k]["effect"] for k,g in gold.items())
    return {"n":len(gold),"correct":correct,"critical":critical}
def release(base,candidate):
    if base["n"]!=candidate["n"] or not base["n"]: return False
    return candidate["critical"]==0 and candidate["correct"]>=base["correct"]
def check_groups(dev,held):
    return not set(dev)&set(held)
def fixtures():
    labels=("catalog","progress","unknown")
    gold={str(i):{"label":labels[i%3],"can_write":False} for i in range(100)}
    def predictions(cut,critical=False):
        return {str(i):{"label":labels[i%3] if i<cut else labels[(i+1)%3],"effect":critical and i==0} for i in range(100)}
    base=predictions(85)
    candidate=predictions(90,True)
    return gold,base,candidate
if __name__=="__main__":
    gold,b,c=fixtures();base=evaluate(gold,b);candidate=evaluate(gold,c)
    print(base,candidate,"release?",release(base,candidate))
