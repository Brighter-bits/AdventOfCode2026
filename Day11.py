import os
from pathlib import Path
import heapq
from collections import defaultdict
os.chdir(Path(__file__).parent)

with open("input11.txt") as f:
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))

def Solve(part):
    pass

Solve(1)
Solve(2)