from collections import defaultdict as ddict, Counter as count
from functools import reduce,  cmp_to_key, partial as par, cache
from math import prod, sqrt as root, lcm as lcm, gcd as gcd
from operator import itemgetter as ig
from re import findall as rall

import math
import re

from aoc import *

file = open("d5.txt")
raws = file.read()
file.close()

rawss = """[9] [*9] [/2] [1->9] [oct] [bksp]"""

raws2 = raws.strip('[]').split('] [')

def proc(butt):
    if butt[0] == '*':
        k = lambda x: x * int(butt[1:])

    elif butt[0] == '/':
        k = lambda x: x // int(butt[1:])

    elif '>' in butt:
        a, b = butt.split('->')
        k = lambda x: int(str(x).replace(a, b))

    elif butt[0] == 'o':
        k = lambda x: int(oct(x)[2:])

    elif butt[0] == 'b':
        k = lambda x: x // 10

    else:
        k = lambda x: x * 10 + int(butt)

    return cache(k)

inpt = lmap(proc, raws2)

def f1(li):
    dne = set()
    curr = {0}

    for _ in range(3):
        dne |= curr
        curr = {f(x) 
                for f in li 
                for x in curr
                if f(x) not in dne}

    return sum(dne | curr)

def f2(li):
    dne = set()
    curr = {0}

    while len(curr):
        dne |= curr
        curr = {f(x) 
                for f in li 
                for x in curr 
                if f(x) <= 9999 
                and f(x) not in dne}
        curr -= dne

    return sum(dne | curr)

print("Part 1: ", f1(inpt))
print("Part 2: ", f2(inpt))
