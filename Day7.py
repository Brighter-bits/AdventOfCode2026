import os
from pathlib import Path
import z3
import re
os.chdir(Path(__file__).parent)
LocationDict:dict[str, Location] = dict()

class Location:
    def __init__(self, name):
        self.name = name
        self.x = None
        self.y = None
        self.xOffsets = []
        self.yOffsets = []
        self.c0s = []
        self.c1s = []
        self.c2s = []

    def Setxy(self, x, y):
        self.x = x
        self.y = y

    def SetOffset(self, x, y, coord) -> bool:
        for i in range(len(self.xOffsets)):
            if x == self.xOffsets[i] and y == self.yOffsets[i] and self.c0s[i] == coord:
                return False
        self.xOffsets.append(x)
        self.yOffsets.append(y)
        self.c0s.append(coord)
        return True

    def SetBetween(self, c1, c2):
        # if self.c1 != None or self.c2 != None:         I'm keeping this here as a reminder of when I discovered you could have multiple betweens
        #     print("Oh FFS", self.name)
        self.c1s.append(c1)
        self.c2s.append(c2)

    def __str__(self):
        return "\t".join([self.name, str(self.x), str(self.y), ",".join(list(map(str, self.xOffsets))), ",".join(list(map(str, self.yOffsets))), ",".join(self.c0s), ",".join(self.c1s), ",".join(self.c2s)])
    

with open("input7.txt") as f: 
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))

    for line in inp:
        line = line.split(" ")
        place = line[0]
        newLocation = Location(place) if place not in LocationDict else LocationDict[place]
        if line[2] == "at":
            coords = list(map(int, line[3].split(",")))
            newLocation.Setxy(*coords)
            LocationDict[place] = newLocation
        elif line[3] == "from":
            offset = list(map(int, line[2].split(",")))
            c1 = line[4]
            newLocation.SetOffset(*offset, c1)
            LocationDict[place] = newLocation

            InverseLocation = Location(c1) if c1 not in LocationDict else LocationDict[c1]
            offset = (-offset[0], -offset[1])
            InverseLocation.SetOffset(*offset, place)
            LocationDict[c1] = InverseLocation
        else:
            coords = (line[3], line[5])
            newLocation.SetBetween(coords[0], coords[1])
            LocationDict[place] = newLocation

def Pass():
    global LocationDict
    Changing = True
    while Changing:
        Changing = False
        currentKeys = list(LocationDict.keys())
        for key in currentKeys:
            currentLocation = LocationDict[key]
            if currentLocation.x == None and currentLocation.c0s != []:
                for i in range(len(currentLocation.c0s)):
                    referenceLocation = LocationDict[currentLocation.c0s[i]]
                    if referenceLocation.x != None:
                        newCoords = (referenceLocation.x + currentLocation.xOffsets[i], referenceLocation.y + currentLocation.yOffsets[i])
                        LocationDict[key].Setxy(*newCoords)
                        Changing = True
                        break

            if currentLocation.c1s != []:
                if len(currentLocation.c1s) > 1:
                    seen = set()
                    for c in currentLocation.c1s + currentLocation.c2s:
                        if c in seen:
                            continue
                        seen.add(c)
                        associations = []
                        for i in range(len(currentLocation.c1s)):
                            if c == currentLocation.c1s[i]:
                                associations.append(currentLocation.c2s[i])
                        for i in range(len(currentLocation.c2s)):
                            if c == currentLocation.c2s[i]:
                                associations.append(currentLocation.c1s[i])
                        if len(associations) > 1:
                            for i in range(len(associations)):
                                for j in range(i+1, len(associations)):
                                    location = Location(associations[i]) if associations[i] not in LocationDict else LocationDict[associations[i]]
                                    if location.SetOffset(0, 0, associations[j]):
                                        LocationDict[associations[i]] = location
                                        Changing = True

                                    location = Location(associations[j]) if associations[j] not in LocationDict else LocationDict[associations[j]]
                                    if location.SetOffset(0, 0, associations[i]):
                                        LocationDict[associations[j]] = location
                                        Changing = True



                for i in range(len(currentLocation.c1s)):
                    if currentLocation.x != None and currentLocation.c1s[i] not in LocationDict and currentLocation.c2s[i] not in LocationDict:
                        continue
                    if currentLocation.x == None and currentLocation.c1s[i] in LocationDict and currentLocation.c2s[i] in LocationDict and LocationDict[currentLocation.c1s[i]].x != None and LocationDict[currentLocation.c2s[i]].x != None:
                        c1, c2 = LocationDict[currentLocation.c1s[i]], LocationDict[currentLocation.c2s[i]]
                        newCoords = ((c1.x + c2.x)//2, (c1.y + c2.y)//2)
                        LocationDict[key].Setxy(*newCoords)
                        Changing = True
                    if currentLocation.x != None and currentLocation.c1s[i] in LocationDict and LocationDict[currentLocation.c1s[i]].x != None:
                        c1 = LocationDict[currentLocation.c1s[i]]
                        c2 = Location(currentLocation.c2s[i]) if currentLocation.c2s[i] not in LocationDict else LocationDict[currentLocation.c2s[i]]
                        offset = (currentLocation.x - c1.x, currentLocation.y - c1.y)
                        if c2.SetOffset(*offset, currentLocation.name):
                            LocationDict[currentLocation.c2s[i]] = c2
                            Changing = True
                    if currentLocation.x != None and currentLocation.c2s[i] in LocationDict and LocationDict[currentLocation.c2s[i]].x != None:
                        c1 = Location(currentLocation.c1s[i]) if currentLocation.c1s[i] not in LocationDict else LocationDict[currentLocation.c1s[i]]
                        c2 = LocationDict[currentLocation.c2s[i]]
                        offset = (currentLocation.x - c2.x, currentLocation.y - c2.y)
                        if c1.SetOffset(*offset, currentLocation.name):
                            LocationDict[currentLocation.c1s[i]] = c1
                            Changing = True

def FindCoordsOfInterest():
    global LocationDict
    ofInterest = set(["X"])
    Changing = True
    while Changing:
        Changing = False
        currentKeys = list(LocationDict.keys())
        for key in currentKeys:
            if key in ofInterest:
                continue
            for interestedKey in ofInterest:
                if re.search(f"(^|[^a-zA-Z0-9]){interestedKey}([^a-zA-Z0-9]|$)", str(LocationDict[key])):
                    ofInterest.add(key)
                    Changing = True
                    break
    return ofInterest


def Z3Solve():
    global LocationDict
    Z3Coords = dict()
    MagicThing = z3.Solver()

    def GetZ3(name):
        if name not in Z3Coords:
            Z3Coords[name] = (z3.Real(f"{name}_X"), z3.Real(f"{name}_Y"))
        return Z3Coords[name]
    
    for key in LocationDict.keys():
        currentLocation = LocationDict[key]
        VarX, VarY = GetZ3(key)
        if currentLocation.x != None:
            MagicThing.add(VarX == currentLocation.x, VarY == currentLocation.y)
            # continue # We shouldn't need any more information? If it was useful, we would have used it already.

        if currentLocation.c0s != []:
            for i in range(len(currentLocation.c0s)):
                altLocation = LocationDict[currentLocation.c0s[i]]
                AltX, AltY = GetZ3(altLocation.name)
                MagicThing.add(AltX + currentLocation.xOffsets[i] == VarX, AltY + currentLocation.yOffsets[i] == VarY)

        if currentLocation.c1s != []:
            for i in range(len(currentLocation.c1s)):
                altName = currentLocation.c1s[i]
                AltX1, AltY1 = GetZ3(altName)

                altName = currentLocation.c2s[i]
                AltX2, AltY2 = GetZ3(altName)
                
                MagicThing.add(VarX == (AltX1 + AltX2)/2, VarY == (AltY1 + AltY2)/2)

    if MagicThing.check() == z3.sat:
        answer = MagicThing.model()
        print(f"{answer[Z3Coords["X"][0]]},{answer[Z3Coords["X"][1]]}")



def Solve():
    global LocationDict
    Z3Solve()
    # Pass()
    print(str(LocationDict["SHOVEL"].x), str(LocationDict["SHOVEL"].y), sep=",")
    total = 0
    with open("ARGH.txt", "w") as f:
        for a in LocationDict.keys():
            f.write(str(LocationDict[a]) + "\n")
            if LocationDict[a].x != None:
                total += 1
    interestingCoords = FindCoordsOfInterest()




Solve()