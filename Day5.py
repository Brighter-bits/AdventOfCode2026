import os
from pathlib import Path
from functools import cache
import sys

sys.setrecursionlimit(1000000)
os.chdir(Path(__file__).parent)

with open("input5.txt") as f: 
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))[0]
    inp = inp.split(" ")
    inp = list(map(lambda x: x.strip("[]"), inp))

def translate(val: str, command):
    match command:
        case "oct":
            return oct(int(val))[2:]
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
    possibleNums = set()
    newVal = translate(val, command)
    possibleNums.add(newVal)

    if depth == 0:
        return possibleNums
    

    for newCommand in inp:
        possibleNums.update(Press(newVal, newCommand, depth-1))

    return possibleNums

seennums = set()

def PressP2(val, command):
    global seennums
    if (val, command) in seennums:
        return
    
    newVal = translate(val, command)

    if len(newVal) > 4:
        return 
    
    seennums.add((val, command))

    for newCommand in inp:
        Press(newVal, newCommand)


def Solve(part):
    global seennums
    seennums = set()
    possibleNums = set()
    for cmd in inp:
        if part == 1:
            possibleNums.update(Press("0", cmd, 2))
        else:
            PressP2("0", cmd)
    if part == 1:
        print(sum(list(map(int, possibleNums))))
    else:
        seennums = list(seennums)
        uniq = []
        for num in seennums:
            if num[0] not in uniq:
                uniq.append(num[0])
        print(sum(list(map(int, uniq))))
        

Solve(1)
Solve(2)