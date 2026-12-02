import os
from pathlib import Path
from itertools import cycle
os.chdir(Path(__file__).parent)

with open("input2.txt") as f: 
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))[0]

sequence = "roygbv"

def orderSequence(seq: str):
    match seq:
        case "r":
            return 0
        case "v":
            return 1
        case "b":
            return 2
        case "g":
            return 3
        case "y":
            return 4
        case "o":
            return 5



def Solve(part):
    global inp
    cPlacement = 0
    total = 0
    if part == 2:
        inp = sorted(inp, key=orderSequence)
    for i in inp:
        placement = sequence.index(i)
        if placement > cPlacement:
            total += placement - cPlacement
        else:
            total += (len(sequence) - cPlacement) + placement
        cPlacement = placement
    print(total)
Solve(1)
Solve(2) 