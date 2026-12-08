import os
from pathlib import Path
from math import sqrt, ceil
os.chdir(Path(__file__).parent)

with open("input8.txt") as f: 
    inp = list(map(lambda x: x.replace("\n", "").split(": ")[1], f.readlines()))
    for i in range(1, 3):
        inp[i] = int(inp[i])

def TriangleNum(n): # Finds the nth triangle number
    return (n**2 + n) // 2

def FindTriangleBase(n): # Finds the smallest triangle triangle number greater than n and returns the base for it
    return ceil((sqrt(8*n + 1) - 1)/2) if n > 0 else 0 # Found this nifty formula while looking for a way to optimise this (O(n) to ~O(1)) which is pretty useful given that this was the slowest part of the code

def BackFind(target): # Slowly works it's way backwards using triangle numbers
    if target < 5: # If the target is less than five, then it's definitely small enough to find the correct letter
        return target
    TriangleBase = FindTriangleBase(target) # Get the triangle number that is the length of the password - the start
    diff = TriangleNum(TriangleBase) - target - len(inp[0]) # Find the difference between the triangle 
    return BackFind(TriangleBase + diff)

def BruteForce(limit): # This just finds the password as given in the instructions. I want to get rid of it, but for some reason, a single letter goes wrong for part 2 when I do. So I've decided it's best to just keep this code here.
    pssword = inp[0] # Load the password
    counter = 0
    while len(pssword) < limit: # While underneath the limit
        pssword += pssword[counter:(2*counter+1)][::-1] # Add the section reversed
        counter += 1
    return pssword

def Solve(part):
    pssword = BruteForce(inp[1] + inp[2] if part == 1 else 4 + len(inp[0])) # Bruteforce the letters we need
    if part == 2:
        inp[1] += 100000000000000 # Implement part 2
    
    for i in range(inp[2]): # For each character
        pointer = BackFind(inp[1] - len(inp[0]) + i) + len(inp[0]) - 1 # Backfind the part of the triangle, then add the beginning onto it and subtract one to turn it into an index
        print(pssword[pointer], end="") # Print the next char
    print("\n", end="")

Solve(1)
Solve(2)