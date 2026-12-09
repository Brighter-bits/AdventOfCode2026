import os
from pathlib import Path
from itertools import product
from collections import defaultdict
import sys

os.chdir(Path(__file__).parent)
sys.setrecursionlimit(1000000)

with open("input9.txt") as f:
    inp = list(map(lambda x: list(x.replace("\n", "")), f.readlines()))
    totalSquares = 0
    for line in inp:
        totalSquares += len(line) - line.count("#")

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

def CheckInBounds(x, y, diffX, diffY, MaxX, MaxY):
    """
    A function I stole from an old piece of code, and really should have turned into a function earlier.
    This checks if the x and y coordinates stay inside the bounds even after being modified
    """
    return y + diffY >= 0 and y + diffY < MaxY and x + diffX >= 0 and x + diffX < MaxX


def CreateUDLR(x, y):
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
    return udlr

def ValidDirectionMovement(symbol, direction):
    match direction:
        case "u":
            if symbol in ["F", "|", "7", "."]:
                return True
        case "d":
            if symbol in ["L", "|", "J", "."]:
                return True
        case "l":
            if symbol in ["F", "-", "L", "."]:
                return True
        case "r":
            if symbol in ["7", "-", "J", "."]:
                return True
    return False

def Flood(inp, x, y): # You know it, you love it
    global visited, GraphDict
    if (x, y) in visited:
        return
    visited.add((x, y))

    if x + 1 < len(inp[0]) and ValidDirectionMovement(inp[y][x+1], "r") and ValidDirectionMovement(inp[y][x], "l"):
        GraphDict[(x, y)].add((x+1, y))
        Flood(inp, x+1, y)
    if x - 1 >= 0 and ValidDirectionMovement(inp[y][x-1], "l") and ValidDirectionMovement(inp[y][x], "r"):
        GraphDict[(x, y)].add((x-1, y))
        Flood(inp, x-1, y)
    if y + 1 < len(inp) and ValidDirectionMovement(inp[y+1][x], "d") and ValidDirectionMovement(inp[y][x], "u"):
        GraphDict[(x, y)].add((x, y+1))
        Flood(inp, x, y+1)
    if  y - 1 >= 0 and ValidDirectionMovement(inp[y-1][x], "u") and ValidDirectionMovement(inp[y][x], "d"):
        GraphDict[(x, y)].add((x, y-1))
        Flood(inp, x, y-1)


def CheckPossibleGraph(cNode, nextNode):
    if len(visited) < len(GraphDict) and all(adj in visited for adj in GraphDict[nextNode]):
        return False
    for adj in GraphDict[cNode]:
        if adj in visited:
            continue
        available = sum(1 for doubleadj in GraphDict[adj] if doubleadj not in visited or doubleadj == nextNode or doubleadj == (0,0))
        if available < 2:
            return False
    return True
        

def FindLoopButWithGraphsNow(cNode = (0, 0)):
    global GraphDict, visited, previous
    if len(previous) == len(GraphDict):
        return (0, 0) in GraphDict[cNode]
    for adj in GraphDict[cNode]:
        if adj in visited:
            continue
        previous.append(adj)
        visited.add(adj)
        if CheckPossibleGraph(cNode, adj) and FindLoopButWithGraphsNow(adj):
            return True
        previous.pop()
        visited.remove(adj)
    return False



        

        

        


def Solve(part):
    global visited, GraphDict, previous
    total = 0
    stillChecking = True
    while stillChecking:
        stillChecking = False
        for x, y in product(range(len(inp[0])), range(len(inp))):
            if inp[y][x] == ".":
                udlr = CreateUDLR(x, y)

                result = CheckAround(*udlr)
                if result != None:
                    inp[y][x] = result
                    stillChecking = True
        
    
    if part == 2:
        visited = set()
        GraphDict = defaultdict(set)
        Flood(inp, 0, 0)
        visited = set()
        visited.add((0, 0))
        previous = [(0, 0)]
        print(FindLoopButWithGraphsNow())




    for x, y in product(range(len(inp[0])), range(len(inp))):
        if inp[y][x] != "." and inp[y][x] != "#":
            total += BaseTime[inp[y][x]] * (y + 1 + (x * 1000))

    print(total)

Solve(1)
Solve(2)
