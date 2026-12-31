"""Numerical symmetric quantizer, not real tensor kernels or model benchmark."""
import math
def quantize(values,bits=4):
    if not values or bits not in (4,8) or any(not math.isfinite(v) for v in values):
        raise ValueError("invalid input")
    limit=(1<<(bits-1))-1
    scale=max(abs(v) for v in values)/limit or 1.0
    q=[max(-limit,min(limit,round(v/scale))) for v in values]
    return q,scale,[v*scale for v in q]
def raw_bytes(params,bits):
    if params<0 or bits<=0: raise ValueError("invalid size")
    return (params*bits+7)//8
if __name__=="__main__":
    x=[-1,-.3,.2,1]
    for bits in (4,8):
        q,s,y=quantize(x,bits);print(bits,q,s,y, [abs(a-b) for a,b in zip(x,y)])
    print("raw 7B GB", [raw_bytes(7_000_000_000,b)/1e9 for b in (16,8,4)])
