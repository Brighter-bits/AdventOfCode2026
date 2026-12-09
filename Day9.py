import os
from pathlib import Path
from itertools import product
os.chdir(Path(__file__).parent)

with open("input9.txt") as f:
    inp = list(map(lambda x: list(x.replace("\n", "")), f.readlines()))

BaseTime = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

def CheckAround(up, down, left, right):
    valid = list(map(lambda x: 1 if isinstance(x, str) and x != "." else 0, [up, down, left, right]))

    if sum(valid) == 2:
        if valid[0] + valid[1] == 2:
            return "|"

        if valid[0] + valid[2] == 2:
            return "J"

        if valid[0] + valid[3] == 2:
            return "L"

        if valid[1] + valid[2] == 2:
            return "7"

        if valid[1] + valid[3] == 2:
            return "F"

        if valid[2] + valid[3] == 2:
            return "-"

    valid = list(map(lambda x: 1 if isinstance(x, str) else 0, [up, down, left, right]))

    if sum(valid) == 2:
        if valid[0] + valid[1] == 2:
            return "|"

        if valid[0] + valid[2] == 2:
            return "J"

        if valid[0] + valid[3] == 2:
            return "L"

        if valid[1] + valid[2] == 2:
            return "7"

        if valid[1] + valid[3] == 2:
            return "F"

        if valid[2] + valid[3] == 2:
            return "-"

    return None

def FindAllValid(up, down, left, right):
    valid = list(map(lambda x: 1 if isinstance(x, str) and x != "." else 0, [up, down, left, right]))

    if sum(valid) == 2:
        if valid[0] + valid[1] == 2:
            return ["|"]

        if valid[0] + valid[2] == 2:
            return ["J"]

        if valid[0] + valid[3] == 2:
            return ["L"]

        if valid[1] + valid[2] == 2:
            return ["7"]

        if valid[1] + valid[3] == 2:
            return ["F"]

        if valid[2] + valid[3] == 2:
            return ["-"]

    valid = list(map(lambda x: 1 if isinstance(x, str) else 0, [up, down, left, right]))
    possibilities = []
    if sum(valid) == 2:
        if valid[0] + valid[1] == 2:
            possibilities.append("|")

        if valid[0] + valid[2] == 2:
            possibilities.append("J")

        if valid[0] + valid[3] == 2:
            possibilities.append("L")

        if valid[1] + valid[2] == 2:
            possibilities.append("7")

        if valid[1] + valid[3] == 2:
            possibilities.append("F")

        if valid[2] + valid[3] == 2:
            possibilities.append("-")
        return possibilities

    return None

def CheckInBounds(x, y, diffX, diffY, MaxX, MaxY):
    """
    A function I stole from an old piece of code, and really should have turned into a function earlier.
    This checks if the x and y coordinates stay inside the bounds even after being modified
    """
    return y + diffY >= 0 and y + diffY < MaxY and x + diffX >= 0 and x + diffX < MaxX

def BackTrack(visited):
    pass

def Solve(part):
    total = 0
    stillChecking = True
    while stillChecking:
        stillChecking = False
        for x, y in product(range(len(inp)), range(len(inp[0]))):
            if inp[y][x] == ".":
                udlr = []
                if CheckInBounds(x, y, 0, -1, len(inp[0]), len(inp)) and inp[y-1][x] in ["F", "|", "7", "."]:
                    udlr.append(inp[y-1][x])
                else:
                    udlr.append(0)

                if CheckInBounds(x, y, 0, 1, len(inp[0]), len(inp)) and inp[y+1][x] in ["L", "|", "J", "."]:
                    udlr.append(inp[y+1][x])
                else:
                    udlr.append(0)

                if CheckInBounds(x, y, -1, 0, len(inp[0]), len(inp)) and inp[y][x-1] in ["F", "-", "L", "."]:
                    udlr.append(inp[y][x-1])
                else:
                    udlr.append(0)

                if CheckInBounds(x, y, 1, 0, len(inp[0]), len(inp)) and inp[y][x+1] in ["7", "-", "J", "."]:
                    udlr.append(inp[y][x+1])
                else:
                    udlr.append(0)

                result = CheckAround(*udlr)
                if result != None:
                    inp[y][x] = result
                    stillChecking = True
    cNode = (0, 0)
    visited = [(0, 0)]
    PossibilityDict = {}
    while True:
        if inp[y][x] != ".":
            if inp[y][x] == "#":
                BackTrack(visited, PossibilityDict)
                continue
            if inp[y][x] == "F":
                if (cNode[0]+1, cNode[1]) in visited and (cNode[0], cNode[1]+1) in visited:
                    BackTrack(visited, PossibilityDict)
                    continue
                elif inp[y+1][x] in visited:
                    visited.append(cNode)
                    cNode = (x+1, y)
                    continue
                else:
                    visited.append(cNode)
                    cNode = (x, y+1)
                    continue
            if inp[y][x]




    for x, y in product(range(len(inp)), range(len(inp[0]))):
        if inp[y][x] != "." and inp[y][x] != "#":
            total += BaseTime[inp[y][x]] * (y + 1 + (x * 1000))

    print(total)

Solve(1)
Solve(2)
