import os
from pathlib import Path
os.chdir(Path(__file__).parent)

with open("input2.txt") as f: 
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))[0]

sequence = "roygbv"

def orderSequence(seq: str): # This is just a function which gives each letter a number which we can use to sort the input, probably not the most efficient but it works.
    match seq:
        case "r": return 0
        case "v": return 1
        case "b": return 2
        case "g": return 3
        case "y": return 4
        case "o": return 5



def Solve(part):
    global inp
    cPlacement = 0 # We start at red
    total = 0

    if part == 2:
        inp = sorted(inp, key=orderSequence) # If we are in Part 2, then sort our input into the optimal order

    for i in inp: # For each letter
        placement = sequence.index(i) 
        if placement > cPlacement: # If the point we're going to doesn't go over the boundary of a cycle, then we can just find the difference with subtraction
            total += placement - cPlacement
        else: # If the point we're going to does go over the boundary of a cycle, then we find the distance to the end of the cycle, then the distance from the start to our new point
            total += (len(sequence) - cPlacement) + placement
        cPlacement = placement # Update the old placement
    print(total) 



Solve(1)
Solve(2)

##################### Everything under here is irrelevant. The working code is above! ####################


def SolvePart2Faster(): # Had a cheeky idea
    """
    So this code works by saying for every letter we either go to the same letter (+6) or we go to the next letter (+5).
    There are 5 changeovers between letters (as we have 6). So we can multiply the number of letters by 6, then subtract one for each changeover (of which there are 5).
    """
    global inp
    print((len(inp) * 6 - 5)) # This only works if the input contains every single colour, if it doesn't then this won't work.


def TimeTest():
    import timeit
    hopefullyFasterTime  = timeit.timeit("SolvePart2Faster()", globals=globals(), number=1000)
    slowTime = timeit.timeit("Solve(2)", globals=globals(), number=1000) # I know this isn't truly accurate, please forgive me
    print(f"Original Time: {slowTime}\tNew Time: {hopefullyFasterTime}") # Original Time: 0.002913033007644117     New Time: 0.0012134520075051114     So it's about 3 times faster!

# TimeTest()