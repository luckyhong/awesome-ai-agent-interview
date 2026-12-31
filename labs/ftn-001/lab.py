"""Hypothetical method selection and break-even, not model training."""
import math
def options(fact_gap,format_gap,persistent_behavior=False,eval_ready=False):
    methods=[]
    if fact_gap: methods.append("retrieval")
    if format_gap: methods.append("schema_or_prompt")
    if persistent_behavior and eval_ready: methods.append("compare_finetuning")
    return methods or ["diagnose_first"]
def break_even(investment,savings):
    if investment<0 or savings<=0: return None
    return math.ceil(investment/savings)
if __name__=="__main__":
    print(options(True,True),options(False,False,True,True))
    print("break even",break_even(2000,.02))
