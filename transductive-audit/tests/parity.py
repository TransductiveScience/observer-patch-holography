from itertools import product, combinations
from fractions import Fraction
from collections import Counter
states = list(product(range(2), repeat=3))
worlds = [{s: Fraction(1,4) for s in states if sum(s)%2 == p} for p in (0,1)]
def marginal(world, indices):
    out = Counter()
    for s, weight in world.items():
        out[tuple(s[i] for i in indices)] += weight
    return dict(out)
assert not set(worlds[0]) & set(worlds[1])
for indices in combinations(range(3),2):
    a,b = [marginal(w,indices) for w in worlds]
    assert a == b
    assert len(a)==4 and all(v==Fraction(1,4) for v in a.values())
    print(indices, a)
print('PASS: identical pair marginals, disjoint global support')
