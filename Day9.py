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

SymbolToDirection = {"|": ["u", "d"], "-": ["l", "r"], "F": ["d", "r"], "7": ["d", "l"], "L": ["u", "r"], "J": ["u", "l"]}
DirectionToSymbol = {"ud": "|", "lr": "-", "dr": "F", "dl": "7", "ur": "L", "ul": "J"}
Step = {"u": (0, -1), "d": (0, 1), "l": (-1, 0), "r": (1, 0)}
Opposite = {"u": "d", "d": "u", "l": "r", "r": "l"}
AllPipes = "|-F7LJ"

def SolveLoop(): # What a mess
    global inp
    cells = []
    for x, y in product(range(len(inp[0])), range(len(inp))):
        if inp[y][x] != "#":
            cells.append((x, y))
    linksRight, linksDown = set(), set()
    chain = {}

    def GetChain(a):
        if a in chain:
            return chain[a]
        else:
            return (a, 1)

    def LinkChains(aNode, bNode):
        endOfA, LengthA = GetChain(aNode)
        endOfB, LengthB = GetChain(bNode)
        if endOfA == bNode:
            return () if LengthA == totalSquares else False 
        undoCommand = (endOfA, chain.get(endOfA), endOfB, chain.get(endOfB))
        chain[endOfA] = (endOfB, LengthA + LengthB)
        chain[endOfB] = (endOfA, LengthA + LengthB)
        return undoCommand

    def UnlinkChains(undo):
        for end, oldEnd in ((undo[0], undo[1]), (undo[2], undo[3])):
            if oldEnd is None:
                del chain[end]
            else:
                chain[end] = oldEnd

    def Choices(x, y, dir):
        newX, newY = x + Step[dir][0], y + Step[dir][1]
        if not (0 <= newX < len(inp[0]) and 0 <= newY < len(inp)) or inp[newY][newX] == "#":
            options = [False]
        elif inp[newY][newX] == ".":
            options = [False, True]
        else:
            options = [Opposite[dir] in SymbolToDirection[inp[newY][newX]]]
        if inp[y][x] in SymbolToDirection:
            options = [opts for opts in options if opts == (dir in SymbolToDirection[inp[y][x]])]
        return options

    def go(i):
        if i == totalSquares:
            return True
        x, y = cells[i]
        up = (x, y - 1) in linksDown
        left = (x - 1, y) in linksRight
        for right in Choices(x, y, "r"):
            for down in Choices(x, y, "d"):
                if up + left + right + down != 2: # Turns out you can just add bools this entire time?
                    continue
                added = []
                valid = True
                for direction, partner, ListOfLinks in ((right, (x + 1, y), linksRight), (down, (x, y + 1), linksDown)):
                    if not direction:
                        continue
                    undoCommand = LinkChains((x, y), partner)
                    if undoCommand is False:
                        valid = False
                        break
                    ListOfLinks.add((x, y))
                    added.append((undoCommand, ListOfLinks))
                if valid and go(i + 1):
                    return True
                for undoCommand, ListOfLinks in reversed(added):
                    UnlinkChains(undoCommand)
                    ListOfLinks.discard((x, y))
        return False

    if not go(0):
        return False

    for x, y in cells:
        if inp[y][x] == ".":
            dirs = ""
            if (x, y - 1) in linksDown:
                dirs += "u"
            if (x, y) in linksDown:
                dirs += "d"
            if (x - 1, y) in linksRight:
                dirs += "l"
            if (x, y) in linksRight:
                dirs += "r"
            inp[y][x] = DirectionToSymbol[dirs]
    return True

        
def Solve(part):
    global inp
    total = 0
    inp, _ = FillIn(inp)
    if part == 2:
        SolveLoop()

    for x, y in product(range(len(inp[0])), range(len(inp))):
        if inp[y][x] != "." and inp[y][x] != "#":
            total += BaseTime[inp[y][x]] * (y + 1 + (x * 1000))

    print(total)

Solve(1)
Solve(2)
