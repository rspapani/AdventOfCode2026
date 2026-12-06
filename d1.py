from collections import defaultdict as ddict, Counter as count
from functools import reduce,  cmp_to_key, partial as par
from math import prod, sqrt as root, lcm as lcm, gcd as gcd
from operator import itemgetter as ig
from re import findall as rall

import math
import re

from aoc import *

file = open("d1.txt")
raws = file.read().splitlines()
file.close()

rws = """
""".splitlines()

def proc(x):
    return int(x)

inpt = lmap(proc, raws)

cn = ddict(int)
def f1(li):
    for x in li:
        cn[x] += 1

    return prod(lzip(*sorted(cn.items(), 
                             key = ig(1)
                            )[-3:]
                    )[0])

def f2(li):
    return prod(lzip(*sorted(cn.items(), 
                             key = ig(1)
                            )[:3]
                    )[0])

print("Part 1: ", f1(inpt))
print("Part 2: ", f2(inpt))
