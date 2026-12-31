"""Actual tiny LoRA matrix update, not a trained adapter."""
def matmul(a,b):
    if not a or not b or not b[0] or any(len(r)!=len(b) for r in a) or any(len(r)!=len(b[0]) for r in b):
        raise ValueError("incompatible matrix dimensions")
    return [[sum(v*b[k][j] for k,v in enumerate(r)) for j in range(len(b[0]))] for r in a]
def merge(w,a,b,scale=1):
    delta=matmul(b,a)
    if len(delta)!=len(w) or any(len(r)!=len(d) for r,d in zip(w,delta)):
        raise ValueError("shape mismatch")
    return [[v+scale*d for v,d in zip(row,dr)] for row,dr in zip(w,delta)]
def separate(w,a,b,x,scale=1):
    base=matmul(w,x);delta=matmul(b,matmul(a,x))
    return [[v+scale*d for v,d in zip(r,dr)] for r,dr in zip(base,delta)]
def counts(din,dout,r):
    if min(din,dout,r)<=0: raise ValueError("positive dimensions")
    return din*dout,r*(din+dout)
if __name__=="__main__":
    w=[[1,2],[3,4]];a=[[1,0]];b=[[2],[1]];x=[[2],[3]]
    print("full, adapter",counts(4096,4096,8))
    print("merged",matmul(merge(w,a,b,.5),x),"separate",separate(w,a,b,x,.5))
