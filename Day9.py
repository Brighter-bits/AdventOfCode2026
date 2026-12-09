import os
from pathlib import Path
from itertools import product
import sys

os.chdir(Path(__file__).parent)
sys.setrecursionlimit(1000000)

with open("input9.txt") as f:
    inp = list(map(lambda x: list(x.replace("\n", "")), f.readlines()))
    totalSquares = 0
    for line in inp:
        totalSquares += len(line) - line.count("#")

BaseTime = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

def CheckAround(up, down, left, right): # Gets the possible connections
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
    cells = [] # The coords of all the squares
    for x, y in product(range(len(inp[0])), range(len(inp))):
        if inp[y][x] != "#":
            cells.append((x, y))
    linksRight, linksDown = set(), set() # Contains which squares connect to the right, and which to the left.
    chain = {} # These are the mini pieces, which will eventually be linked to create the loop

    def GetChain(a): # Gets the information from the chain
        if a in chain:
            return chain[a]
        else:
            return (a, 1) # If the square isn't in a chain, then it's alone and has a length of one

    def LinkChains(aNode, bNode):
        endOfA, LengthA = GetChain(aNode) # Grab each node's chain
        endOfB, LengthB = GetChain(bNode)
        if endOfA == bNode:
            return () if LengthA == totalSquares else False # Return false if they've already connected, and return an empty undo command if we're done
        undoCommand = (endOfA, chain.get(endOfA), endOfB, chain.get(endOfB)) # This is the information needed to go back to how things were
        chain[endOfA] = (endOfB, LengthA + LengthB) # Link the two nodes together through their chains
        chain[endOfB] = (endOfA, LengthA + LengthB)
        return undoCommand

    def UnlinkChains(undo): # This resets the chains back to how they were
        for end, oldEnd in ((undo[0], undo[1]), (undo[2], undo[3])):
            if oldEnd is None:
                del chain[end]
            else:
                chain[end] = oldEnd

    def Choices(x, y, dir):
        newX, newY = x + Step[dir][0], y + Step[dir][1] # Get the coordinates of the next square
        if not (0 <= newX < len(inp[0]) and 0 <= newY < len(inp)) or inp[newY][newX] == "#": # If it's off the map or a block, then we can't go there.
            options = [False]
        elif inp[newY][newX] == ".": # If it's a dot then we COULD go there
            options = [False, True]
        else:
            options = [Opposite[dir] in SymbolToDirection[inp[newY][newX]]] # If not, then the only way this works is if the next square accepts us
        if inp[y][x] in SymbolToDirection: # However, if the current square is predetermined, then we can only go in that direction
            options = [opts for opts in options if opts == (dir in SymbolToDirection[inp[y][x]])]
        return options

    def go(i):
        if i == totalSquares: # If we've reached the end, then cheer
            return True
        x, y = cells[i]
        up = (x, y - 1) in linksDown # Check if the cell above us comes down into us
        left = (x - 1, y) in linksRight # Checks if the cell left of us comes into us
        for right in Choices(x, y, "r"):
            for down in Choices(x, y, "d"): # Get the trues and falses for right and down
                if up + left + right + down != 2: # Turns out you can just add bools this entire time?
                    continue
                added = []
                valid = True
                for direction, partner, ListOfLinks in ((right, (x + 1, y), linksRight), (down, (x, y + 1), linksDown)): # Get the choice of either linking right or down
                    if not direction: # If we can't go in that direction, then give up
                        continue
                    undoCommand = LinkChains((x, y), partner) # Link thechains and get the undo command
                    if undoCommand is False: # If the chains are connected and we've not gotten all the squares, then we have a subloop and this is invalid
                        valid = False
                        break
                    ListOfLinks.add((x, y)) # Add the coordinate to it's direction set
                    added.append((undoCommand, ListOfLinks)) # Add the undo command and the set the command refers to
                if valid and go(i + 1): # If everything was valid, then keep going
                    return True
                for undoCommand, ListOfLinks in reversed(added): # If there was an invalid, then unlink every link we've recently made.
                    UnlinkChains(undoCommand)
                    ListOfLinks.discard((x, y))
        return False

    if not go(0):
        return False

    for x, y in cells: # Finally, place the circuit on the grid.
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
        SolveLoop() # This pains me

    for x, y in product(range(len(inp[0])), range(len(inp))):
        if inp[y][x] != "." and inp[y][x] != "#":
            total += BaseTime[inp[y][x]] * (y + 1 + (x * 1000))

    print(total)

Solve(1)
Solve(2)
