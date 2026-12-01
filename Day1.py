import os
from pathlib import Path
from collections import Counter
from math import prod
os.chdir(Path(__file__).parent)

with open("input1.txt") as f: # Open input1 and read it's contents, parsing each line as a new element in the list inp
    inp = list(map(int, list(map(lambda x: x.replace("\n", ""), f.readlines()))))

newCounter = Counter(inp) # Create a Counter from inp. Counters are special dictionaries which are specialised for Counting how many of something we have.

def Solve(part): # This is Solve, we run it to get our output. Everything above is always shared so we don't want to rerun it every single time.
    Three = newCounter.most_common(3) if part == 1 else newCounter.most_common()[-3:] # If part is 1, then Three is the most common three, else it's the least common three
    print(prod(list(map(lambda x: int(x[0]), Three)))) # Take the keys from three and multiply them together
        
Solve(1) # Solve Part 1
Solve(2) # Solve Part 2