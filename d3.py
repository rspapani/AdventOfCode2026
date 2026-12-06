from collections import defaultdict as ddict, Counter as count
from functools import reduce,  cmp_to_key, partial as par
from math import prod, sqrt as root, lcm as lcm, gcd as gcd
from operator import itemgetter as ig
from re import findall as rall

import math
import re

from aoc import *

file = open("d3.txt")
raws = file.read().splitlines()
file.close()

rawss = """#.###
.##.#
##.##
.#.#.
.##.#""".splitlines()

def proc(x):
    return [y == '#' for y in x]

inpt = lmap(proc, raws)

def f1(li):
    
    outs = 0
    trees = set()

    for y, row in enumerate(li):
        for x, tree in enumerate(row):
            if tree:
                trees.add(y + (x * 1j))

                for d in range(1, min(x, y) + 1):
                    x2 = x - d
                    y2 = y - d

                    tl =  y2 + (x2 * 1j)
                    bl =  y + (x2 * 1j)
                    tr =  y2 + (x * 1j)

                    outs += (tl in trees) and (tr in trees) and (bl in trees)

    return outs

def f2(li):
    outs = 0
    trees = set()

    for y, row in enumerate(li):
        for x, tree in enumerate(row):
            if tree:
                t1 = y + (x * 1j)x

                for t2 in trees:
                    if t2.real <= t1.real and t2.imag <= t1.imag:
                        dv = t2 - t1
                        rdv = dv * (-1j)

                        t3 = t1 + rdv
                        t4 = t2 + rdv

                        outs += (t3 in trees) and (t4 in trees)
                
                trees.add(t1)

    return outs
            

print("Part 1: ", f1(inpt))
print("Part 2: ", f2(inpt))
