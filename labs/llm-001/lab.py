"""Numerical single-head scaled attention, not a trained model."""
import math
def attend(q, keys, values, visible):
    if not q or len(keys)!=len(values) or len(keys)!=len(visible) or not any(visible):
        raise ValueError("invalid dimensions or all-masked row")
    if any(len(k)!=len(q) for k in keys) or not values[0] or any(len(v)!=len(values[0]) for v in values):
        raise ValueError("invalid vector dimensions")
    scores=[sum(a*b for a,b in zip(q,k))/math.sqrt(len(q)) if allowed else -math.inf for k,allowed in zip(keys,visible)]
    m=max(scores);exp=[math.exp(s-m) for s in scores];z=sum(exp)
    weights=[e/z for e in exp]
    return weights,[sum(w*v[i] for w,v in zip(weights,values)) for i in range(len(values[0]))]
if __name__=="__main__":
    for mask in ([True,True],[True,False]):
        print(attend([1,0],[[1,0],[0,1]],[[2,0],[0,4]],mask))
