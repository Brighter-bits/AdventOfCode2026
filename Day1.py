import os
from pathlib import Path
from collections import Counter
from math import prod
os.chdir(Path(__file__).parent)
inp = ""

Parts = []
with open("input1.txt") as f:
    inp = list(map(int, list(map(lambda x: x.replace("\n", ""), f.readlines()))))

def Solve(part):
    newCounter = Counter()
    newCounter.update(inp)
    if part == 1:
        Three = newCounter.most_common(3)
    else:
        elements = newCounter.items()
        elements = sorted(elements, key=lambda x: x[1])
        Three = elements[:3]
    print(prod(list(map(lambda x: int(x[0]), Three))))
        





for i in range(1, 4):
    Solve(i)