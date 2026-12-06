import os
from pathlib import Path
from collections import defaultdict
import heapq
from itertools import product
from math import sqrt
os.chdir(Path(__file__).parent)

with open("input6.txt") as f: 
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))
    grid = defaultdict(list) # The first thing we need to do is make a grid with all of the connections. We of course use a defaultdict for this, so that we don't have to deal with handling a key not being in the list yet
    for line in inp:
        start, ends = line.split("-")
        ends = list(map(int, ends.split(",")))
        start = [int(start)] + ends
        for i in range(1, len(start)):
            grid[start[0]].append(start[i]) # The first light connects with all of the other lights
            grid[start[i]].append(start[0]) # The other lights connect with the first but not each other

    for key in grid.keys(): # Now just to ensure that all our connections are unique, we quickly turn each connection list into a set, then back again
        grid[key] = list(set(grid[key]))


def Dijkstra(connections, start) -> dict: # YAY!
    """
    Does it even need an introduction? Find the shortest path from one point to any other point in a graph
    """
    distances = {node:float("infinity") for node in connections.keys()} # Set distance to infinity
    distances[start] = 0 # Set the current distance to zero
    queue = []
    heapq.heappush(queue, (0, start)) # Start at the start
    while queue:
        newDistance, node = heapq.heappop(queue) # Take the node we still haven't dealt with that has the shortest distance
        if newDistance > distances[node]: # If the "newDistance" is longer than the current shortest distance, get rid of it
            continue
        for adjacent in connections[node]: # For each adjacent connection
            distanceSum = newDistance + 1 # Move one space
            if distanceSum < distances[adjacent]: # And for each adjacent node it's shorter for
                distances[adjacent] = distanceSum # set the new shortest route
                heapq.heappush(queue, (distanceSum, adjacent)) # add it to the heapq to be recalculated
    return distances

def FindAllPossibleCoords(oldCoord, distance):
    """
    This just finds the ring of possible coords a set manhattan distance away from a coordinate
    """
    newCoords = set()
    for x1, y1 in product(range(-distance, distance + 1), range(-distance, distance + 1)): # Check every possible coordinate we could get to if the diagonal of a square was 1 not root 2. It's pretty inefficient but it gets the job done.
        if abs(x1) + abs(y1) == distance: # If we're at the right distance away
            newCoords.add((oldCoord[0] + x1, oldCoord[1] + y1)) # Add the coord to the newCoords
    return newCoords

COORDS = [(47, 30), (29, 59), (56, 35)] # A list containing the coords of 1, 2 and 3

def Solve(part):
    if part == 1:
        corners = list(map(lambda x: x[0], sorted(list(grid.items()), key=lambda x: len(x[1]))[:4])) # Grabs the corners of the grid which will only have two connections
        sideLength = int(sqrt(len(grid))) # Since the grid is a square, we can find the side length by just rooting the grid's length
        lengths = [Dijkstra(grid, corners[i]) for i in range(4)] # Find the distance of every coordinate from the corners
        for key in grid.keys():
            if all(lengths[a][key] == sideLength - 1 for a in range(4)) and len(grid[key]) == 4: # Find the one coord which is the sidelength - 1 from all the corners
                print(key) # Then print it
                break
    elif part == 2:
        lengths = [Dijkstra(grid, i)[2026] for i in range(1, 4)] # Find the distance to 2026 from 1, 2 and 3
        possibleSets: list[set] = []
        for i in range(3):
            distance = lengths[i]
            possibleSets.append(FindAllPossibleCoords(COORDS[i], distance)) # Find all the coordinate which lie on the circumference
        possibleLocations = possibleSets[0] & possibleSets[1] & possibleSets[2] # Find whichever coordinate lies on all three
        print(possibleLocations) # Print it!
    
Solve(1)
Solve(2)