import os
from pathlib import Path
os.chdir(Path(__file__).parent)

with open("input8.txt") as f: 
    inp = list(map(lambda x: x.replace("\n", "").split(": ")[1], f.readlines()))
    for i in range(1, 3):
        inp[i] = int(inp[i])

def TriangleNum(n):
    return (n**2 + n) // 2

def FindTriangleBase(n):
    TriangleBase = 0
    while True:
        TriangleBase += 1
        if TriangleNum(TriangleBase) >= n:
            break
    return TriangleBase

def BackFind(target, TriangleBase):
    if target < 30:
        return target
    end = TriangleNum(TriangleBase)
    diff = end - target - len(inp[0])
    # print(TriangleBase + diff)
    return BackFind(TriangleBase + diff, FindTriangleBase(TriangleBase + diff))

def BruteForce(limit):
    pssword = inp[0]
    counter = 0
    while len(pssword) < limit:
        pssword += pssword[counter:(2*counter+1)][::-1]
        counter += 1
    return pssword

def Solve(part):
    pssword = BruteForce(inp[1] + inp[2] if part == 1 else 68)
    if part == 2:
        inp[1] += 100000000000000
        base = FindTriangleBase(inp[1] - len(inp[0]))
        for i in range(inp[2]):
            if inp[1] - len(inp[0]) + i > TriangleNum(base):
                base += 1
            pointer = BackFind(inp[1] - len(inp[0]) + i, base) + len(inp[0]) - 1
            print(pssword[pointer], end="")
            # print(pssword[72], pssword[16])
            # print(pointer)
    if part == 1:
        print(pssword[:67])
        print(pssword[inp[1]-1:inp[1] + inp[2] - 1])

# Solve(1)
Solve(2)