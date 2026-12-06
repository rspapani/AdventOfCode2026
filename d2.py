from collections import defaultdict as ddict, Counter as count
from functools import reduce,  cmp_to_key, partial as par
from math import prod, sqrt as root, lcm as lcm, gcd as gcd
from operator import itemgetter as ig
from re import findall as rall

import math
import re

from aoc import *

file = open("d2.txt")
raws = file.read().splitlines()
file.close()

rws = """roygbvroygbvroygbv
""".splitlines()

raws = list(raws[0])

def proc(x):
    return 'roygbv'.index(x)

inpt = lmap(proc, raws)

def f1(li):
    li = [0] + li
    return sum((y - x)%6 if y != x else 6 for x,y in zip(li, li[1:]))

def f2(li):
    cnts = [0]*6

    for i in li:
        cnts[i] += 1

    outs = sum([[i]*cnt for i, cnt in enumerate(cnts)][:0:-1], start = [0] * cnts[0])
    return f1(outs)


print("Part 1: ", f1(inpt))
print("Part 2: ", f2(inpt))
