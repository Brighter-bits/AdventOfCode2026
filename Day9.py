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
    Mandatory = list(map(lambda x: 1 if isinstance(x, str) and x != "." else 0, [up, down, left, right]))

    if sum(Mandatory) == 2:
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

    valid = list(map(lambda x: 1 if isinstance(x, str) else 0, [up, down, left, right]))
    possibilities = []
    if sum(Mandatory) == 1:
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
            if valid[2] + valid[1] == 2:
                possibilities.append("7")
            if valid[2] + valid[1] == 2:
                possibilities.append("7")

    return possibilities

def CheckInBounds(x, y, diffX, diffY, MaxX, MaxY):
    """
    A function I stole from an old piece of code, and really should have turned into a function earlier.
    This checks if the x and y coordinates stay inside the bounds even after being modified
    """
    return y + diffY >= 0 and y + diffY < MaxY and x + diffX >= 0 and x + diffX < MaxX

def BackTrack(visited, PossibilityDict: dict[tuple[int, int], list[str]]):
    while True:
        lastNode = visited[-1]

        try:
            AllPossibilities = PossibilityDict[lastNode]
        except:
            del visited[-1]
            continue
        x = lastNode[0]
        y = lastNode[1]

        index = AllPossibilities.index(inp[y][x])
        if index + 1 == len(AllPossibilities):
            del visited[-1]
            del PossibilityDict[lastNode]
            inp[y][x] = "."
            continue
        inp[y][x] = AllPossibilities[index + 1]
        break
    return visited, PossibilityDict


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

def CheckForNoDots():
    return True

def Solve(part):
    total = 0
    stillChecking = True
    while stillChecking:
        stillChecking = False
        for x, y in product(range(len(inp)), range(len(inp[0]))):
            if inp[y][x] == ".":
                udlr = CreateUDLR(x, y)

                result = CheckAround(*udlr)
                if result != None:
                    inp[y][x] = result
                    stillChecking = True
    
    if part == 2:
        cNode = (0, 0)
        visited = []
        PossibilityDict = {}
        while True:
            x = cNode[0]
            y = cNode[1]
            if (cNode == (0, 0)) and len(visited) > 5:
                if CheckForNoDots():
                    break
                else:
                    visited.insert(0, (0, 0))
                    visited, PossibilityDict = BackTrack(visited, PossibilityDict)
                    cNode = visited[-1]
                    del visited[-1]
                    continue
            if (cNode == (1, 0) or cNode == (0, 1)) and len(visited) > 5:
                if visited[0] == (0, 0):
                    del visited[0]

            if inp[y][x] != ".":
                match inp[y][x]:
                    case "#":
                        visited, PossibilityDict = BackTrack(visited, PossibilityDict)
                        cNode = visited[-1]
                        del visited[-1]
                        continue

                    case "F":
                        if (cNode[0]+1, cNode[1]) in visited and (cNode[0], cNode[1]+1) in visited:
                            visited, PossibilityDict = BackTrack(visited, PossibilityDict)
                            cNode = visited[-1]
                            del visited[-1]
                            continue
                        elif (cNode[0], cNode[1]+1) in visited:
                            visited.append(cNode)
                            cNode = (x+1, y)
                            continue
                        else:
                            visited.append(cNode)
                            cNode = (x, y+1)
                            continue

                    case "7":
                        if (cNode[0]-1, cNode[1]) in visited and (cNode[0], cNode[1]+1) in visited:
                            visited, PossibilityDict = BackTrack(visited, PossibilityDict)
                            cNode = visited[-1]
                            del visited[-1]
                            continue
                        elif (cNode[0], cNode[1]+1) in visited:
                            visited.append(cNode)
                            cNode = (x-1, y)
                            continue
                        else:
                            visited.append(cNode)
                            cNode = (x, y+1)
                            continue

                    case "L":
                        if (cNode[0]+1, cNode[1]) in visited and (cNode[0], cNode[1]-1) in visited:
                            visited, PossibilityDict = BackTrack(visited, PossibilityDict)
                            cNode = visited[-1]
                            del visited[-1]
                            continue
                        elif (cNode[0], cNode[1]-1) in visited:
                            visited.append(cNode)
                            cNode = (x+1, y)
                            continue
                        else:
                            visited.append(cNode)
                            cNode = (x, y-1)
                            continue

                    case "J":
                        if (cNode[0]-1, cNode[1]) in visited and (cNode[0], cNode[1]-1) in visited:
                            visited, PossibilityDict = BackTrack(visited, PossibilityDict)
                            cNode = visited[-1]
                            del visited[-1]
                            continue
                        elif (cNode[0], cNode[1]-1) in visited:
                            visited.append(cNode)
                            cNode = (x-1, y)
                            continue
                        else:
                            visited.append(cNode)
                            cNode = (x, y-1)
                            continue

                    case "|":
                        if (cNode[0], cNode[1]+1) in visited and (cNode[0], cNode[1]-1) in visited:
                            visited, PossibilityDict = BackTrack(visited, PossibilityDict)
                            cNode = visited[-1]
                            del visited[-1]
                            continue
                        elif (cNode[0], cNode[1]-1) in visited:
                            visited.append(cNode)
                            cNode = (x, y+1)
                            continue
                        else:
                            visited.append(cNode)
                            cNode = (x, y-1)
                            continue

                    case "-":
                        if (cNode[0]-1, cNode[1]) in visited and (cNode[0]+1, cNode[1]) in visited:
                            visited, PossibilityDict = BackTrack(visited, PossibilityDict)
                            cNode = visited[-1]
                            del visited[-1]
                            continue
                        elif (cNode[0]+1, cNode[1]) in visited:
                            visited.append(cNode)
                            cNode = (x-1, y)
                            continue
                        else:
                            visited.append(cNode)
                            cNode = (x+1, y)
                            continue
            else:
                AllPossibilities = FindAllValid(*CreateUDLR(x, y))
                if AllPossibilities == []:
                    visited, PossibilityDict = BackTrack(visited, PossibilityDict)
                    cNode = visited[-1]
                    del visited[-1]
                    continue
                PossibilityDict[cNode] = AllPossibilities
                inp[y][x] = AllPossibilities[0]




    for x, y in product(range(len(inp)), range(len(inp[0]))):
        if inp[y][x] != "." and inp[y][x] != "#":
            total += BaseTime[inp[y][x]] * (y + 1 + (x * 1000))

    print(total)

Solve(1)
Solve(2)
