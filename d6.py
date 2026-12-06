from collections import defaultdict as ddict, Counter as count
from functools import reduce,  cmp_to_key, partial as par, cache
from math import prod, sqrt as root, lcm as lcm, gcd as gcd
from operator import itemgetter as ig
from re import findall as rall

import math
import re

from aoc import *

file = open("d6.txt")
raws = file.read().splitlines()
file.close()

rws = """
""".splitlines()


def proc(x):
    frm, to = x.split('-')
    return frm, to.split(',')

inpt = ddict(list)

for node, conns in lmap(proc, raws):
    inpt[node].extend(conns)

    for conn in conns:
        inpt[conn].append(node)

def f1(li):
    popped = set()
    edges = {i:set() for i in range(5)}

    for node, conns in li.items():
        edges[len(conns)].add(node)
    
    def shift(node):
        for i in range(4, 0, -1):
            if node in edges[i]:
                edges[i].remove(node)
                edges[i - 1].add(node)
                return i -1

    def trav(cands, node):
        cands.remove(node)
        edges[1].discard(node)
        edges[2].discard(node)

        nexts = set()
        for remedge in li[node]:
            sval = shift(remedge)

            if sval in (1,2):
                nexts.add(remedge)

        return nexts
    
    while not edges[0]:
        cands = edges[2] | edges[3]
        nexts = edges[2]

        while len(cands):
            curr = min(nexts & cands)
            nexts = trav(cands, curr)

    return min(edges[0])

def f2(li):
    def flooddist(node, fps):
        fds = {ch:0 for ch in fps}

        dne = set()
        curr = {node}
        
        i = 0
        while not all(fds.values()):
            for pos in curr:
                if pos in fds:
                    fds[pos] = i

            dne |= curr
            curr = {npos
                    for pos in curr
                    for npos in li[pos]
                    if npos not in dne}
            i += 1

        return fds

    fps = {"1":47+30j, "2":29+59j, "3":56+35j}
    fds = flooddist("2026", fps)

    radius = lambda d, pos: {pos + dp
                                for i in range(d + 1)
                                for dp in ((i + (d-i) * 1j) * rot
                                            for rot in (1, 1j, -1, -1j))}

    cands = reduce(lambda a, b: a & b, 
                    (radius(fds[ch], fps[ch]) 
                        for ch in fps))

    return cands
    

print("Part 1: ", f1(inpt))
print("Part 2: ", f2(inpt))
