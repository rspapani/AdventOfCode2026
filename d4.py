from collections import defaultdict as ddict, Counter as count
from functools import reduce,  cmp_to_key, partial as par
from math import prod, sqrt as root, lcm as lcm, gcd as gcd
from operator import itemgetter as ig
from re import findall as rall

import math
import re

from aoc import *

file = open("d4.txt")
raws = file.read().splitlines()
file.close()

rawss = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???""".splitlines()

def proc(x):
    return x

inpt = lmap(proc, raws)

def iscyc(seq, k):
    valid = lambda li: reduce(lambda a, b: max(a,b) 
                                            if (b in [a, '?'] 
                                                or a == '?') 
                                            else '~', li
                                ) != '~'

    return all(valid(seq[i::k]) 
                        for i in range(k))

def mincyc(seq):
    for k in range(1, len(seq)):
        if iscyc(seq, k):
            return k
    
    return len(seq)

def f1(li):
    return sum(mincyc(barc.strip('?')) 
                if len(barc.strip('?')) > 1 
                else 1 
                for barc in li)

def f2(li):
    return f1(["".join(li)])

print("Part 1: ", f1(inpt))
print("Part 2: ", f2(inpt))
