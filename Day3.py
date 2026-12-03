import os
from pathlib import Path
from itertools import product
os.chdir(Path(__file__).parent)

with open("input3.txt") as f: 
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))

def MakeSquare(TopLefty, TopLeftx, BottomLefty):
    """
    Why did I stop doing these?
    A function for checking if a square can be made with this configuration
    """
    SideLength = BottomLefty - TopLefty
    if TopLeftx + SideLength >= len(inp): return False # If we go out of bounds, then it's not a square
    if inp[TopLefty][TopLeftx] != "#": return False # Then check each corner. Top Left
    if inp[BottomLefty][TopLeftx] != "#": return False # Bottom Left
    if inp[TopLefty][TopLeftx + SideLength] != "#": return False # Top Right
    if inp[BottomLefty][TopLeftx + SideLength] != "#": return False # Top Left
    return True

def CheckInBounds(x, y, diffX, diffY, MaxX, MaxY):
    """
    A function I stole from an old piece of code, and really should have turned into a function earlier.
    This checks if the x and y coordinates stay inside the bounds even after being modified
    """
    return y + diffY >= 0 and y + diffY < MaxY and x + diffX >= 0 and x + diffX < MaxX

def CheckTrees(Tree1, Tree2, Rot):
    """
    This is just a nice wrapper for CheckInBounds.
    """
    return CheckInBounds(Tree1[0], Tree1[1], Rot[0], Rot[1], len(inp[0]), len(inp)) and CheckInBounds(Tree2[0], Tree2[1], Rot[0], Rot[1], len(inp[0]), len(inp))

def CheckRotatedSquare(Tree1:tuple[int, int], Tree2:tuple[int, int]):
    FoundSquares = [] # We can find up to two squares per two points
    diff = [Tree2[0] - Tree1[0], Tree2[1] - Tree1[1]] # Find the initial vector between the Trees
    Rot90 = [-diff[1], diff[0]] # Rotate by 90 Degrees (square corners must be 90 deg)
    RotMin90 = [diff[1], -diff[0]] # Rotate by -90 Degrees

    if CheckTrees(Tree1, Tree2, Rot90) and inp[Tree1[1] + Rot90[1]][Tree1[0] + Rot90[0]] == "#" and inp[Tree2[1] + Rot90[1]][Tree2[0] + Rot90[0]] == "#": # If adding the vector stays in the bounds and the points where the vectors end up are trees
        FoundSquares.append(sorted([[Tree1[0], Tree1[1]], [Tree2[0], Tree2[1]], [Tree1[0] + Rot90[0], Tree1[1] + Rot90[1]], [Tree2[0] + Rot90[0], Tree2[1] + Rot90[1]]])) # We then sort the trees to make it easier to compare 
    if CheckTrees(Tree1, Tree2, RotMin90) and inp[Tree1[1] + RotMin90[1]][Tree1[0] + RotMin90[0]] == "#" and inp[Tree2[1] + RotMin90[1]][Tree2[0] + RotMin90[0]] == "#": # Do the same with -90 degrees
        FoundSquares.append(sorted([[Tree1[0], Tree1[1]], [Tree2[0], Tree2[1]], [Tree1[0] + RotMin90[0], Tree1[1] + RotMin90[1]], [Tree2[0] + RotMin90[0], Tree2[1] + RotMin90[1]]]))
    return FoundSquares



def Solve(part):
    total = 0
    if part == 1:
        for TopLefty, TopLeftx in product(range(len(inp)), range(len(inp[0]))): # For every square
            if inp[TopLefty][TopLeftx] == "#": # If it's a tree
                for BottomLefty in range(TopLefty, len(inp)): # Then check all the squares below it, and then check if it's a tree
                    if TopLefty == BottomLefty:
                        continue
                    if MakeSquare(TopLefty, TopLeftx, BottomLefty):
                        total += 1
    elif part == 2:
        Trees: list[tuple[int, int]] = []
        for TopLefty, TopLeftx in product(range(len(inp)), range(len(inp[0]))): # We make a list of all the trees
            if inp[TopLefty][TopLeftx] == "#":
                Trees.append([TopLeftx, TopLefty])

        Squares = []
        for i in range(len(Trees)):
            for j in range(i, len(Trees)):
                if i == j:
                    continue
                newSquares = CheckRotatedSquare(Trees[i], Trees[j]) # Then for every pair of points we check if there are any rotated squares about
                for square in newSquares:
                    if square not in Squares: # If there are new squares which aren't in the list yet, then add them
                        Squares.append(square)
        total = len(Squares) # The total is the length of our squares

    print(total)

Solve(1)
Solve(2)