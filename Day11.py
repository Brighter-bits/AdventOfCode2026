import os
from pathlib import Path
os.chdir(Path(__file__).parent)

class instruction:
    def __init__(self):
        self.accumulatorFirst = None
        self.value = None
        self.greaterThan = None
        self.conditionValue = None

with open("input11.txt") as f:
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))
    InstructList: list[instruction] = []
    for line in inp:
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
    run = sorted(run)
    if cmd.greaterThan:
        run[not meetingCondition] = [max(run[not meetingCondition], cmd.conditionValue + 1), min(run[not meetingCondition], cmd.conditionValue)][not meetingCondition] # I just checked this, and this works, this is cursed as hell.
    else:
        run[meetingCondition] = [min(run[meetingCondition], cmd.conditionValue - 1), max(run[meetingCondition], cmd.conditionValue)][not meetingCondition]

    if run[1] < run[0]:
        return None

    return tuple(run)

def MergeRanges(ranges):
    ranges = sorted(list(set(ranges)))
    newRanges = []
    merging = True
    while merging and len(ranges) > 1:
        merging = False
        justMerged = False
        for i in range(len(ranges)-1):
            if ranges[i][0] <= ranges[i+1][0] and ranges[i+1][0] <= ranges[i][1] <= ranges[i+1][1]+1:
                newRanges.append((ranges[i][0], max(ranges[i][1], ranges[i+1][1])))
                merging = True
                justMerged = True
            elif ranges[i][0] <= ranges[i+1][0] and ranges[i][1]+1 >= ranges[i+1][1]:
                newRanges.append((ranges[i][0], max(ranges[i][1], ranges[i+1][1])))
                merging = True
                justMerged = True
            elif ranges[i][1] + 1 == ranges[i+1][0]:
                newRanges.append((ranges[i][0], ranges[i+1][1]))
                merging = True
                justMerged = True
            else:
                if not justMerged:
                    newRanges.append(ranges[i])
                if i == len(ranges)-2:
                    newRanges.append(ranges[i+1])
                justMerged = False
        ranges = newRanges
        newRanges = []

    return ranges

def Solve(part):
    acc = 2026
    if part == 1:
        for cmd in InstructList:
            if cmd.conditionValue != None and ((cmd.greaterThan and acc <= cmd.conditionValue) or (not cmd.greaterThan and acc >= cmd.conditionValue)):
                continue
            acc = acc + cmd.value if cmd.accumulatorFirst else cmd.value - acc
        print(acc)
    elif part == 2:
        ranges = [(2026, 2026)]
        for cmd in InstructList[::-1]:
            if cmd.conditionValue == None:
                ranges = list(map(lambda x: tuple(map(lambda y: y - cmd.value if cmd.accumulatorFirst else cmd.value - y, x)), ranges))
            else:
                for i in range(len(ranges)):
                    newRun = tuple(map(lambda y: y - cmd.value if cmd.accumulatorFirst else cmd.value - y, ranges[i]))
                    ranges[i] = CutBoundaries(ranges[i], cmd, False)
                    newRun = CutBoundaries(newRun, cmd, True)
                    ranges.append(newRun)
                ranges = MergeRanges([a for a in ranges if a != None])
        print(sum(list(map(lambda x: x[1]-x[0]+1, ranges))))




Solve(1)
Solve(2)