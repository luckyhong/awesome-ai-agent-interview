"""Absolute majority over fixed answers; invalid/refused outputs remain in denominator."""
from collections import Counter
def vote(answers):
    if not answers:
        return None
    counts=Counter(a for a in answers if a is not None)
    if not counts:
        return None
    answer,count=counts.most_common(1)[0]
    return answer if count>len(answers)/2 else None
def independent_three(p):
    if not 0<=p<=1: raise ValueError("invalid probability")
    return 3*p*p*(1-p)+p**3
if __name__=="__main__":
    for answers in (["42","41","42","7","42"],["41","41","42","41","41"],["42","41"],[None,"42",None]):
        print(answers,vote(answers))
    print("independent binary example",independent_three(.7))
