import os
from pathlib import Path
from itertools import product
os.chdir(Path(__file__).parent)

with open("input3.txt") as f: 
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))

def MakeSquare(TopLefty, TopLeftx, BottomLefty):
    if TopLeftx + BottomLefty - TopLefty >= len(inp): return False
    if inp[TopLefty][TopLeftx] != "#": return False
    if inp[BottomLefty][TopLeftx] != "#": return False
    if inp[TopLefty][TopLeftx + (BottomLefty - TopLefty)] != "#": return False
    if inp[BottomLefty][TopLeftx + (BottomLefty - TopLefty)] != "#": return False
    return True

def CheckInBounds(x, y, diffX, diffY, MaxX, MaxY):
    return True if y + diffY >= 0 and y + diffY < MaxY and x + diffX >= 0 and x + diffX < MaxX else False


def CheckRotatedSquare(Tree1:tuple[int, int], Tree2:tuple[int, int]):
    FoundSquares = []
    diff = [Tree2[0] - Tree1[0], Tree2[1] - Tree1[1]]
    Rot90 = [-diff[1], diff[0]]
    RotMin90 = [diff[1], -diff[0]]

    if CheckInBounds(Tree1[0], Tree1[1], Rot90[0], Rot90[1], len(inp[0]), len(inp)) and CheckInBounds(Tree2[0], Tree2[1], Rot90[0], Rot90[1], len(inp[0]), len(inp)) and inp[Tree1[1] + Rot90[1]][Tree1[0] + Rot90[0]] == "#" and inp[Tree2[1] + Rot90[1]][Tree2[0] + Rot90[0]] == "#":
        FoundSquares.append(sorted([[Tree1[0], Tree1[1]], [Tree2[0], Tree2[1]], [Tree1[0] + Rot90[0], Tree1[1] + Rot90[1]], [Tree2[0] + Rot90[0], Tree2[1] + Rot90[1]]], key=lambda x: x[0]**2 + x[1]**3))
    if CheckInBounds(Tree1[0], Tree1[1], RotMin90[0], RotMin90[1], len(inp[0]), len(inp)) and CheckInBounds(Tree2[0], Tree2[1], RotMin90[0], RotMin90[1], len(inp[0]), len(inp)) and inp[Tree1[1] + RotMin90[1]][Tree1[0] + RotMin90[0]] == "#" and inp[Tree2[1] + RotMin90[1]][Tree2[0] + RotMin90[0]] == "#":
        FoundSquares.append(sorted([[Tree1[0], Tree1[1]], [Tree2[0], Tree2[1]], [Tree1[0] + RotMin90[0], Tree1[1] + RotMin90[1]], [Tree2[0] + RotMin90[0], Tree2[1] + RotMin90[1]]], key=lambda x: x[0]**2 + x[1]**3))
    return FoundSquares



def Solve(part):
    total = 0
    if part == 1:
        for TopLefty, TopLeftx in product(range(len(inp)), range(len(inp[0]))):
            if inp[TopLefty][TopLeftx] == "#":
                for BottomLefty in range(TopLefty, len(inp)):
                    if TopLefty == BottomLefty:
                        continue
                    if MakeSquare(TopLefty, TopLeftx, BottomLefty):
                        total += 1
    elif part == 2:
        Trees: list[tuple[int, int]] = []
        for TopLefty, TopLeftx in product(range(len(inp)), range(len(inp[0]))):
            if inp[TopLefty][TopLeftx] == "#":
                Trees.append([TopLeftx, TopLefty])

        Squares = []
        for i in range(len(Trees)):
            for j in range(i, len(Trees)):
                if i == j:
                    continue
                newSquares = CheckRotatedSquare(Trees[i], Trees[j])
                for square in newSquares:
                    if square not in Squares:
                        Squares.append(square)
        total = len(Squares)

    print(total)

Solve(1)
Solve(2)