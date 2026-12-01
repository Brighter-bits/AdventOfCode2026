import os
from pathlib import Path
os.chdir(Path(__file__).parent)

with open("input1.txt") as f: 
    inp = list(map(int, list(map(lambda x: x.replace("\n", ""), f.readlines()))))


def Solve(part):
    pass

Solve(1)
Solve(2) 