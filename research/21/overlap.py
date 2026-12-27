"""Finite counterexamples. Ordered triples of nonempty sets, no sampling."""
from itertools import combinations, product
from functools import reduce
from operator import and_


def cases(n):
    possible = range(1, 1 << n)
    pairwise, shared = 0,0
    for sets in product(possible, repeat=3):
        if all(a & b for a,b in combinations(sets,2)):
            pairwise += 1
            shared += int(reduce(and_,sets) != 0)
    return (len(possible)**3,pairwise,shared,pairwise-shared)


if __name__ == "__main__":
    print("actions | ordered triples | all pairs intersect | common action | false assurances")
    for n in range(2,6):
        print(n,*cases(n),sep=" | ")
    assert cases(2)[3]==0 and cases(3)[3]==6
