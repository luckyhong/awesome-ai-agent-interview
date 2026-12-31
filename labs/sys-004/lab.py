"""Cohort-based hypothetical cost; not model/provider prices."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Cohort:
    count:int
    input_tokens:int
    output_tokens:int
    input_price:float
    output_price:float
    hit_fraction:float=0.0
    hit_price_factor:float=0.1
    # Explicit provider-verified batch factors; do not assume stacking.
    input_factor:float=1.0
    output_factor:float=1.0
def costs(cohorts):
    ins=outs=0.0
    for c in cohorts:
        if min(c.count,c.input_tokens,c.output_tokens,c.input_price,c.output_price,c.hit_price_factor,c.input_factor,c.output_factor)<0 or not 0<=c.hit_fraction<=1:
            raise ValueError("invalid cohort")
        ins+=c.count*c.input_tokens*c.input_price*((1-c.hit_fraction)+c.hit_fraction*c.hit_price_factor)*c.input_factor/1e6
        outs+=c.count*c.output_tokens*c.output_price*c.output_factor/1e6
    return ins,outs,ins+outs
def example(hit=0):
    return [Cohort(30000,2000,500,10,30,hit),Cohort(70000,2000,500,1,3,hit)]
if __name__=="__main__":
    print("base",costs([Cohort(100000,2000,500,10,30)]))
    print("route",costs(example()))
    print("cache",costs(example(.6)))
    print("same average hit, correlated",costs([Cohort(30000,2000,500,10,30,0),Cohort(70000,2000,500,1,3,6/7)]))
