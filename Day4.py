import os
from pathlib import Path
from itertools import cycle
os.chdir(Path(__file__).parent)

with open("input4.txt") as f: 
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))

# justQuestionMarks = r"^\?+$" # A regex solution for testing question marks I have just realised I really didn't need

def Check(instruction, target):
    """
    Turns instruction in to a cycle, then cycles through to check if it actually works.
    """
    instruction = cycle(instruction)
    for char in target:
        if char == "?": # If it's a question mark, then our instruction can be anything, so just move on
            next(instruction)
            continue
        if next(instruction) != char:
            return False
    return True

def GetEveryXchar(offset, loop, line):
    """
    This function goes along the line, and checks for what a ? at the offset would have to be.
    It does this by checking every nth character taking into account the offset,
    if they are all the same letter, then we return the letter the ? has to be.
    If every nth char is a ?, then we can have anything.
    But if there is more than one character the ? could be, then we return a Mismatch 
    """
    colour = ""
    for character in line[offset::loop]:
        if character != "?":
            if colour == "": # If we've only had ?s so far, then we can set our colour
                colour = character
            elif colour != character: # If we already had a colour, and this new letter doesn't match, then return a mismatch
                return "Mismatch"
    return colour if colour != "" else "?" # Return a colour if we have one, if not, then return a ?

def FindInstructionLength(line):
    """
    This takes in a line, and goes letter by letter to build the entire instruction.
    """
    instruction = ""
    for char in line:
        instruction += char # Add an extra character on as the previous instruction failed
        SubbedInstruction = list(instruction) # Create a copy of instruction that we can mess with safely
        Possibilities = ""
        for i in range(len(instruction)):
            if instruction[i] == "?": # For every question mark
                Possibilities = GetEveryXchar(i, len(instruction), line) # We find what values it could hold
                if Possibilities == "Mismatch": # If it can hold multiple, then it's invalid and we're going to have to add another char and try again
                    break
                elif Possibilities == "?": # This means that the ? could take any form, so we just set it to r.
                    SubbedInstruction[i] = "r"
                else: # If none of those were true, then we got a valid response, and can replace the question mark with it
                    SubbedInstruction[i] = Possibilities
        if Possibilities == "Mismatch": # This just skips doing the check if there was a mismatch
            continue 
        if Check("".join(SubbedInstruction), line): # If we found the instruction, then break and return.
            break
    return len(instruction)

        
def Solve(part):
    global inp
    total = 0
    if part == 1:
        for line in inp:
            total += FindInstructionLength(line)
    elif part == 2:
        inp = "".join(inp)
        total = FindInstructionLength(inp)
    print(total)
        
Solve(1)
Solve(2)