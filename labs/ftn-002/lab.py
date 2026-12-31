"""Actual scalar DPO objective for two choices with fixed reference.
No LLM, optimizer state, sequence model or preference dataset.
"""
import math
def softplus(x):
    return max(x,0)+math.log1p(math.exp(-abs(x)))
def sigmoid(x):
    return 1/(1+math.exp(-x)) if x>=0 else math.exp(x)/(1+math.exp(x))
def loss(policy_margin,ref_margin=0,beta=1):
    if beta<=0: raise ValueError("positive beta")
    return softplus(-beta*(policy_margin-ref_margin))
def grad(policy_margin,ref_margin=0,beta=1):
    if beta<=0: raise ValueError("positive beta")
    return -beta*sigmoid(-beta*(policy_margin-ref_margin))
def optimize(margin=0,ref=0,beta=1,steps=10,lr=.5):
    for _ in range(steps):
        margin-=lr*grad(margin,ref,beta)
    return margin
if __name__=="__main__":
    print([loss(m) for m in (0,2,-2)])
    m=optimize()
    print("margin before 0 after",m,"loss",loss(m))
