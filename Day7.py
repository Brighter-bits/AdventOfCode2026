import os
from pathlib import Path
import z3
os.chdir(Path(__file__).parent)
LocationDict:dict[str, Location] = dict()

class Location:
    """
    A class containing all the information you might want to know about a location
    """
    def __init__(self, name):
        self.name = name # The name (label) of the location
        self.x = None # The x coord
        self.y = None # The y coord
        self.xOffsets = [] # These next three pieces are for offsets. These store the x and y offsets for a coordinate in c0
        self.yOffsets = []
        self.c0s = []
        self.c1s = [] # These two hold the coordinates for in betweens
        self.c2s = []

    def Setxy(self, x, y): # This sets x and y
        self.x = x
        self.y = y

    def SetOffset(self, x, y, coord): # This adds an offset to the location
        self.xOffsets.append(x)
        self.yOffsets.append(y)
        self.c0s.append(coord)

    def SetBetween(self, c1, c2): # This adds any betweens
        # if self.c1 != None or self.c2 != None:         I'm keeping this here as a reminder of when I discovered you could have multiple betweens
        #     print("Oh FFS", self.name)
        self.c1s.append(c1)
        self.c2s.append(c2)

    def __str__(self): # This is just a function for debugging, it just dumps all of the Location's variables.
        return "\t".join([self.name, str(self.x), str(self.y), ",".join(list(map(str, self.xOffsets))), ",".join(list(map(str, self.yOffsets))), ",".join(self.c0s), ",".join(self.c1s), ",".join(self.c2s)])
    

with open("input7.txt") as f: 
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))

    for line in inp:
        line = line.split(" ")
        place = line[0]
        newLocation = Location(place) if place not in LocationDict else LocationDict[place] # If we have already added the coordinate to the list (from an InverseLocation or having more than one instruction), then use that rather than making a new object.
        if line[2] == "at": # If it's an at, then we just grab the coords and set them
            coords = list(map(int, line[3].split(",")))
            newLocation.Setxy(*coords)
            LocationDict[place] = newLocation
        elif line[3] == "from": # If it's a from, then we do basically the same as for the at, but we also include the inverse.
            offset = list(map(int, line[2].split(",")))
            c1 = line[4]
            newLocation.SetOffset(*offset, c1)
            LocationDict[place] = newLocation

            InverseLocation = Location(c1) if c1 not in LocationDict else LocationDict[c1]
            offset = (-offset[0], -offset[1])
            InverseLocation.SetOffset(*offset, place)
            LocationDict[c1] = InverseLocation
        else: # If none of those were true, then it's an in-between
            coords = (line[3], line[5])
            newLocation.SetBetween(coords[0], coords[1])
            LocationDict[place] = newLocation

def Solve():
    global LocationDict
    Z3Coords = dict() # A dictionary which maps the labels to the variables
    MagicThing = z3.Solver() # The z3 solver, which is what takes in the inputs and then computes them. It's basically magic.

    def GetZ3(name): # Writing this out over and over got very tiresome, so it's now a function. It gets the variables associated with a label, and if the dictionary doesn't have the labels yet, then add them
        if name not in Z3Coords:
            Z3Coords[name] = (z3.Real(f"{name}_X"), z3.Real(f"{name}_Y"))
        return Z3Coords[name]
    
    for key in LocationDict.keys():
        currentLocation = LocationDict[key]
        VarX, VarY = GetZ3(key) # First get the X and Y variables for this specific location
        if currentLocation.x != None: # If we know the coordinates already, then set them
            MagicThing.add(VarX == currentLocation.x, VarY == currentLocation.y)

        if currentLocation.c0s != []: # If we have some offsets
            for i in range(len(currentLocation.c0s)):
                altLocation = LocationDict[currentLocation.c0s[i]] # Grab the relative Location, then grab it's coordinates. Then set our X variable to be equal to the relative Location's coordinates + our offsets
                AltX, AltY = GetZ3(altLocation.name)
                MagicThing.add(AltX + currentLocation.xOffsets[i] == VarX, AltY + currentLocation.yOffsets[i] == VarY)

        if currentLocation.c1s != []: # If we have some in-betweens
            for i in range(len(currentLocation.c1s)):
                altName = currentLocation.c1s[i] # Grab the coordinates of both of the in-betweens
                AltX1, AltY1 = GetZ3(altName)

                altName = currentLocation.c2s[i]
                AltX2, AltY2 = GetZ3(altName)
                
                MagicThing.add(VarX == (AltX1 + AltX2)/2, VarY == (AltY1 + AltY2)/2) # Set our variables to be exactly in the middle of the two coordinates

    if MagicThing.check() == z3.sat: # This checks if the equations are even solvable
        answer = MagicThing.model() # This actually solves them 
        print(f"{answer[Z3Coords["SHOVEL"][0]]},{answer[Z3Coords["SHOVEL"][1]]}") # Hooray, Shovel
        print(f"{answer[Z3Coords["X"][0]]},{answer[Z3Coords["X"][1]]}") # Hooray, possibly explosive barrel

Solve()