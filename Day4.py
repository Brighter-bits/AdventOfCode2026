import os
from pathlib import Path
from itertools import cycle, product
import re
os.chdir(Path(__file__).parent)

with open("input4.txt") as f: 
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))

justQuestionMarks = r"^\?+$"

def Check(instruction, target):
    instruction = cycle(instruction)
    for char in target:
        if char == "?":
            next(instruction)
            continue
        if next(instruction) != char:
            return False
    return True

def FindInstructionLength(line):
    if re.match(justQuestionMarks, line):
        return 1

    letters = set(a for a in list(line) if a != "?")
    counter = len(letters)

    if counter == 1:
        return 1

    while True: # Watch this not work
        for instruction in product(letters, repeat=counter):
            if Check("".join(instruction), line):
                return counter
        counter += 1
        if counter > len(line) + 1:
            raise ValueError

def GetEveryXchar(offset, loop):
    colour = ""
    for character in inp[offset::loop]:
        if character != "?":
            if colour == "":
                colour = character
            elif colour != character:
                return "Mismatch"
    return colour if colour != "" else "?"
        
def Solve(part):
    global inp
    total = 0
    if part == 1:
        for line in inp:
            total += FindInstructionLength(line)
        print(total)
    elif part == 2:
        inp = "".join(inp)
        instruction = ""
        for char in inp:
            instruction += char
            SubbedInstruction = list(instruction)
            Possibilities = ""
            for i in range(len(instruction)):
                if instruction[i] == "?":
                    Possibilities = GetEveryXchar(i, len(instruction))
                    if Possibilities == "Mismatch":
                        break
                    elif Possibilities == "?":
                        SubbedInstruction[i] = "r"
                    else:
                        SubbedInstruction[i] = Possibilities
            if Possibilities == "Mismatch":
                continue 
            if Check("".join(SubbedInstruction), inp):
                print(len(instruction))
                exit()
    
        
Solve(1)
Solve(2)