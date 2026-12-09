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
            if valid[3] + valid[1] == 2:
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
    for line in inp:
        if "." in line:
            return False
    return True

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

def LoopBacktrack():
    pass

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
        visited = set([0, 0])
        previous = [(0, 0)]
        print(FindLoopButWithGraphsNow())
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




    for x, y in product(range(len(inp[0])), range(len(inp))):
        if inp[y][x] != "." and inp[y][x] != "#":
            total += BaseTime[inp[y][x]] * (y + 1 + (x * 1000))

    print(total)

Solve(1)
Solve(2)
