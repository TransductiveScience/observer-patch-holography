from itertools import product, combinations
from collections import Counter
from fractions import Fraction

for n in range(2, 9):
    states = list(product(range(2), repeat=n))
    worlds = [{s: Fraction(1, 2**(n-1)) for s in states if sum(s)%2 == p} for p in (0,1)]
    assert not set(worlds[0]) & set(worlds[1])
    checked = 0
    for k in range(n):
        for indices in combinations(range(n), k):
            marginals = []
            for world in worlds:
                out = Counter()
                for s,w in world.items():
                    out[tuple(s[i] for i in indices)] += w
                marginals.append(out)
            assert marginals[0] == marginals[1]
            assert len(marginals[0]) == 2**k
            assert all(w == Fraction(1,2**k) for w in marginals[0].values())
            checked += 1
    print(f'n={n}: PASS, {checked} proper subsets')
