import os
from pathlib import Path
import sys

sys.setrecursionlimit(1000000)
os.chdir(Path(__file__).parent)

with open("input5.txt") as f: 
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))[0]
    inp = inp.split(" ")
    inp = list(map(lambda x: x.strip("[]"), inp))

def translate(val: str, command):
    """
    Translates the value into the new value according to the command given.
    """
    match command:
        case "oct":
            return oct(int(val))[2:] # They had this the entire time? I went searching online and found this
        case "bksp":
            return val[:-1] if len(val) > 1 else "0"
    
    if "*" in command:
        return str(int(val) * int(command[1:]))
    if "/" in command:
        return str(int(val) // int(command[1:]))
    if "->" in command:
        return val.replace(command[0], command[-1])
    if val == "0":
        return command
    else:
        return val + command if val != "0" else command
    

def Press(val, command, depth):
    """
    Simulates the press of a button
    """
    possibleNums = set()
    newVal = translate(val, command) # Get the value after pressing the button
    possibleNums.add(newVal)

    if depth == 0: # If we're at the end, just return the current number
        return possibleNums
    
    for newCommand in inp: # Try every possible button press and update the set
        possibleNums.update(Press(newVal, newCommand, depth-1))

    return possibleNums

seennums = set() # Rather than returning the values, we just have a large global set which is continuously pushed to.

def PressP2(val, command):
    """
    Simulates the press of a button, but with Part 2
    """
    global seennums
    if (val, command) in seennums: # If we've done this before, just return
        return
    
    newVal = translate(val, command)

    if len(newVal) > 4: # If the length of the value is greater than 4, then we return
        return 
    
    seennums.add((val, command))

    for newCommand in inp:
        PressP2(newVal, newCommand)


def Solve(part):
    global seennums
    seennums = set()
    possibleNums = set()
    for cmd in inp: # Try every possible first button press
        if part == 1:
            possibleNums.update(Press("0", cmd, 2))
        else:
            PressP2("0", cmd)

    if part == 1:
        print(sum(list(map(int, possibleNums))))
    else:
        seennums = list(seennums)
        uniq = []
        for num in seennums: # We now strip away the commands and extract all the unique numbers
            if num[0] not in uniq:
                uniq.append(num[0])
        print(sum(list(map(int, uniq))))
        

Solve(1)
Solve(2)