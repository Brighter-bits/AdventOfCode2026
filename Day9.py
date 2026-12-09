import os
from pathlib import Path
from itertools import product
from copy import deepcopy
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

def FindAllValid(up, down, left, right):
    Mandatory = list(map(lambda x: 1 if isinstance(x, str) and x != "." else 0, [up, down, left, right]))
    valid = list(map(lambda x: 1 if isinstance(x, str) else 0, [up, down, left, right]))
    possibilities = []
    if sum(Mandatory) > 2:
        return []
    elif sum(Mandatory) == 2:
        if Mandatory[0] + Mandatory[1] == 2:
            return ["|"]

        if Mandatory[0] + Mandatory[2] == 2:
            return ["J"]

        if Mandatory[0] + Mandatory[3] == 2:
            return ["L"]

        if Mandatory[1] + Mandatory[2] == 2:
            return ["7"]

        if Mandatory[1] + Mandatory[3] == 2:
            return ["F"]

        if Mandatory[2] + Mandatory[3] == 2:
            return ["-"]
    elif sum(Mandatory) == 1:
        if Mandatory[0] == 1:
            if valid[0] + valid[1] == 2:
                possibilities.append("|")
            if valid[0] + valid[2] == 2:
                possibilities.append("J")
            if valid[0] + valid[3] == 2:
                possibilities.append("L")
        elif Mandatory[1] == 1:
            if valid[0] + valid[1] == 2:
                possibilities.append("|")
            if valid[2] + valid[1] == 2:
                possibilities.append("7")
            if valid[3] + valid[1] == 2:
                possibilities.append("F")
        elif Mandatory[2] == 1:
            if valid[0] + valid[2] == 2:
                possibilities.append("J")
            if valid[2] + valid[1] == 2:
                possibilities.append("7")
            if valid[2] + valid[3] == 2:
                possibilities.append("-")
        else:
            if valid[0] + valid[3] == 2:
                possibilities.append("L")
            if valid[3] + valid[1] == 2:
                possibilities.append("F")
            if valid[2] + valid[3] == 2:
                possibilities.append("-")
    else:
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
            if symbol in ["F", "|", "7"]:
                return True
        case "d":
            if symbol in ["L", "|", "J"]:
                return True
        case "l":
            if symbol in ["F", "-", "L"]:
                return True
        case "r":
            if symbol in ["7", "-", "J"]:
                return True
    return False

def FillIn(grid):
    stillChecking = True
    changed = []
    while stillChecking:
        stillChecking = False
        for x, y in product(range(len(grid[0])), range(len(grid))):
            if grid[y][x] == ".":
                udlr = CreateUDLR(x, y)

                result = CheckAround(*udlr)
                if result != None:
                    changed.append((x, y))
                    grid[y][x] = result
                    stillChecking = True
    return grid, changed

Directions = {"|": ["u", "d"], "-": ["l", "r"], "F": ["d", "r"], "7": ["d", "l"], "L": ["u", "r"], "J": ["u", "l"]}
Step = {"u": (0, -1), "d": (0, 1), "l": (-1, 0), "r": (1, 0)}
Opposite = {"u": "d", "d": "u", "l": "r", "r": "l"}
AllPipes = "|-F7LJ"

def InValidChosen():
    global inp
    visited = set()
    for x, y in product(range(len(inp[0])), range(len(inp))):
        if (x, y) in visited or inp[y][x] not in Directions:
            continue
        start = (x, y)
        direction = Directions[inp[y][x]][0]
        Cx, Cy = x, y
        length = 0
        while True:
            visited.add((Cx, Cy))
            length += 1
            Cx, Cy = Cx + Step[direction][0], Cy + Step[direction][1]
            if (Cx, Cy) == start:
                if length < totalSquares:
                    return True                       
                break
            if (Cx, Cy) in visited or inp[Cy][Cx] not in Directions:
                break                                   
            direction = next(d for d in Directions[inp[Cy][Cx]] if d != Opposite[direction])
    return False

def SolveRecursion(chosen):
    global inp, PossibilityDict
    if InValidChosen():
        return None
    PossibilityDict = {}
    for x, y in product(range(len(inp[0])), range(len(inp))):
        if inp[y][x] == ".":
            newChoices = FindAllValid(*CreateUDLR(x, y))
            if newChoices == []:
                return None
            PossibilityDict[(x, y)] = newChoices

    smallest = None
    for possibility in PossibilityDict.keys():
        if possibility not in chosen and (smallest == None or len(PossibilityDict[possibility]) < len(PossibilityDict[smallest])):
            smallest = possibility
    if smallest == None:
        return chosen

    for choice in PossibilityDict[smallest]:
        inp[smallest[1]][smallest[0]] = choice
        chosen[smallest] = choice
        
        inp, changed = FillIn(inp)
        changed.append((smallest[1], smallest[0]))

        result = SolveRecursion(chosen)

        if result == None:
            for coord in changed:
                inp[coord[1]][coord[0]] = "."
        else:
            return result

        
def Solve(part):
    global inp
    total = 0
    inp, _ = FillIn(inp)
        
    
    if part == 2:
        # inpSpapshots()
        chosen = {}
        SolveRecursion(chosen)
            
            





    for x, y in product(range(len(inp[0])), range(len(inp))):
        if inp[y][x] != "." and inp[y][x] != "#":
            total += BaseTime[inp[y][x]] * (y + 1 + (x * 1000))

    print(total)

Solve(1)
Solve(2)
