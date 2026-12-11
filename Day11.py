import os
from pathlib import Path
os.chdir(Path(__file__).parent)

class instruction:
    """
    A class which contains all you might need to know about an instruction.
    
    """
    def __init__(self):
        self.accumulatorFirst = None # When the accumulator comes first, the operation is addition, when it isn't, it's subtraction
        self.value = None # The operation#s value
        self.greaterThan = None # If the condition is a greater than or less than
        self.conditionValue = None # The value we are comparing against

with open("input11.txt") as f:
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))
    InstructList: list[instruction] = []
    for line in inp: # Turn each line into an instruction. Apparently you can just use exec, but that won't help for Part 2 anyway.
        line = line.split(" ")[2:]
        newInstruction = instruction()
        if line[0] == "acc":
            newInstruction.accumulatorFirst = True
            newInstruction.value = int(line[2])
        else:
            newInstruction.accumulatorFirst = False
            newInstruction.value = int(line[0])

        if len(line) > 4:
            if line[5] == ">":
                newInstruction.greaterThan = True
            else:
                newInstruction.greaterThan = False
            newInstruction.conditionValue = int(line[-1])
        InstructList.append(newInstruction)


def CutBoundaries(run, cmd:instruction, meetingCondition):
    """
    Takes a range, and cuts it so that it is on the correct side of a condition.
    It was originally meant to be succinct, but now it just looks like a mess. To put it simply 0 if False and 1 is True, and as seen yesterday, you can just treat them like ints.
    """
    run = sorted(run)
    if cmd.greaterThan:
        run[not meetingCondition] = [max(run[not meetingCondition], cmd.conditionValue + 1), min(run[not meetingCondition], cmd.conditionValue)][not meetingCondition] # I just checked this, and this works, this is cursed as hell.
    else:
        run[meetingCondition] = [min(run[meetingCondition], cmd.conditionValue - 1), max(run[meetingCondition], cmd.conditionValue)][not meetingCondition]

    if run[1] < run[0]: # If we now have an invalid range, then return None
        return None

    return tuple(run)

def MergeRanges(ranges):
    """
    A likely overcomplicated function to merge ranges together
    """
    ranges = sorted(list(set(ranges))) # get rid of any duplicated and sort the list
    newRanges = []
    merging = True
    while merging and len(ranges) > 1:
        merging = False
        justMerged = False
        for i in range(len(ranges)-1):
            if ranges[i][0] <= ranges[i+1][0] and ranges[i+1][0] <= ranges[i][1] <= ranges[i+1][1]: # This merges ranges where the top of the first range is inbetween the second. E.g   1-5, 3-8 -> 1-8
                newRanges.append((ranges[i][0], ranges[i+1][1])) # Add the new range.
                merging = True # Do another pass over the ranges later
                justMerged = True # Next loop, don't append this range if it doesn't merge upwards.
            elif ranges[i][0] <= ranges[i+1][0] and ranges[i][1]+1 >= ranges[i+1][1]: # This merges ranges where one range is inbetween another. E.g 1-10, 4-5 -> 1-10
                newRanges.append((ranges[i][0], max(ranges[i][1], ranges[i+1][1])))
                merging = True
                justMerged = True
            elif ranges[i][1] + 1 == ranges[i+1][0]: # This is just a simple function which merges adjacent ranges. E.g 1-4, 5-6 -> 1-6
                newRanges.append((ranges[i][0], ranges[i+1][1]))
                merging = True
                justMerged = True
            else:
                if not justMerged: # If we didn't merge this with the previous range, and we didn't merge it with the next range, then it's fine as it is
                    newRanges.append(ranges[i])
                if i == len(ranges)-2: # If we're on the second to last range and we don't merge up, we won't be passing over the last range, so add it now
                    newRanges.append(ranges[i+1])
                justMerged = False
        ranges = newRanges # set our new ranges
        newRanges = [] # RESET THE NEWRANGES!!!

    return ranges

def Solve(part):
    acc = 2026
    if part == 1:
        for cmd in InstructList: # For each command
            if cmd.conditionValue != None and ((cmd.greaterThan and acc <= cmd.conditionValue) or (not cmd.greaterThan and acc >= cmd.conditionValue)): # If the condition is not met, skip the instruction
                continue
            acc = acc + cmd.value if cmd.accumulatorFirst else cmd.value - acc # If not, then carry out the instruction
        print(acc)
    elif part == 2:
        ranges = [(2026, 2026)] # Find the initial range
        for cmd in InstructList[::-1]: # Go backwards
            if cmd.conditionValue == None: # If there isn't a condition, then apply the inverse of the instruction to all values in all ranges
                ranges = list(map(lambda x: tuple(map(lambda y: y - cmd.value if cmd.accumulatorFirst else cmd.value - y, x)), ranges))
            else:
                for i in range(len(ranges)): # For each range
                    newRun = tuple(map(lambda y: y - cmd.value if cmd.accumulatorFirst else cmd.value - y, ranges[i])) # Assume that the condition holds
                    ranges[i] = CutBoundaries(ranges[i], cmd, False) # Add the version where the condition doesn't hold
                    ranges.append(CutBoundaries(newRun, cmd, True)) # Add the version where the condition does hold
                ranges = MergeRanges([a for a in ranges if a != None]) # Get rid of any ranges which don't work, and then merge them all
        print(sum(list(map(lambda x: x[1]-x[0]+1, ranges)))) # Calculate the numbers in the ranges and print the result.


Solve(1)
Solve(2)