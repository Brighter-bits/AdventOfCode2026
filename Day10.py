import os
from pathlib import Path
import heapq
from collections import defaultdict
os.chdir(Path(__file__).parent)

with open("input10.txt") as f:
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))
    newRegion = []
    Regions = []
    for line in inp: # Split the input into regions.
        if line != "":
            newRegion.append(line)
        else:
            Regions.append(newRegion)
            newRegion = []
    Regions.append(newRegion)

def FindLetter(num, grid):
    answer = []
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == num:
                answer.append((x, y))
    return answer

def Flood(inp, x, y):
    """
    A simple floodfill algorithm that returns all the coordinates of each block
    I keep forgetting that these triple quotation mark comments exist.
    """
    global visited, GraphDict, end
    if (x, y) in visited:
        return
    visited.add((x, y))
    GraphDict[(x, y)] = []

    if (inp[y][x]) == "@":
        end = (x, y)

    if inp[y][x+1] != "#":
        GraphDict[(x, y)].append((x+1, y))
        Flood(inp, x+1, y)
    if inp[y][x-1] != "#":
        GraphDict[(x, y)].append((x-1, y))
        Flood(inp, x-1, y)
    if inp[y+1][x] != "#":
        GraphDict[(x, y)].append((x, y+1))
        Flood(inp, x, y+1)
    if inp[y-1][x] != "#":
        GraphDict[(x, y)].append((x, y-1))
        Flood(inp, x, y-1)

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

def GetHeuristic(coords, HeurDicts):
    """
    This grabs the distance of every coordinate from the end, it then finds the maximum distance as the Heuristic
    """
    total = []
    for i in range(len(coords)):
        total.append(HeurDicts[i][coords[i]])
    return max(total)

def LTS(list):
    """
    Converts a list into a string
    """
    string = ""
    for part in list:
        for piece in part:
            string += str(piece) + "|"
        string = string[:-1]
        string += ","
    return string[:-1]

def ApplyDirection(dir, robots):
    """
    Takes the robots and applies a direction to each one
    """
    match dir:
        case "u":
            return list(map(lambda x: (x[0], x[1]-1), robots))
        case "d":
            return list(map(lambda x: (x[0], x[1]+1), robots))
        case "l":
            return list(map(lambda x: (x[0]-1, x[1]), robots))
        case "r":
            return list(map(lambda x: (x[0]+1, x[1]), robots))

def UndoDirection(dir, robot):
    """
    Undoes the direction of a single robot. This is used when bashing a wall
    """
    match dir:
        case "u":
            return (robot[0], robot[1]+1)
        case "d":
            return (robot[0], robot[1]-1)
        case "l":
            return (robot[0]+1, robot[1])
        case "r":
            return (robot[0]-1, robot[1])

def AStar(startPoints:set, HeurDicts, GraphDicts, endPoints):
    """
    A "modified A* algorithm". For some reason I've thought of about five different flirty comments I could put here as a joke?
    """
    Distances = defaultdict(lambda: float("inf")) # Since we don't know every single possible combination of coordinates, we're using a defaultdict

    import heapq
    queue = []

    heapq.heappush(queue, (GetHeuristic(startPoints, HeurDicts), 0, [a for a in startPoints])) # We store our coordinates as a list of tuples
    StartToFinish = None # The final time
    Visited = set() 
    while queue:
        CHeuristic, CDistance, CNodes = heapq.heappop(queue) # Pop the lowest heuristic
        if CNodes == endPoints: # If we're at the end then set our return value, and get out of the loop
            StartToFinish = CDistance
            break

        if CDistance > Distances[LTS(CNodes)]: # If this distance is greater than the shortest distance we already have to this position, then don't use it
            continue
        
        Visited.add(LTS(CNodes)) # Since we're using A*, we don't want to go backwards

        for dir in "udlr": # Try each direction
            newNodes = ApplyDirection(dir, CNodes)

            for i in range(len(newNodes)): # Undo any directions which bash a wall
                if newNodes[i] not in GraphDicts[i]:
                    newNodes[i] = UndoDirection(dir, newNodes[i])
            
            if LTS(newNodes) in Visited: # Check if we've actually moved, or are going backwards
                continue
            
            if CDistance + 1 < Distances[LTS(newNodes)]: # If we have a new shorter distance then add it to the queue
                Distances[LTS(newNodes)] = CDistance + 1
                heapq.heappush(queue, (GetHeuristic(newNodes, HeurDicts) + CDistance, CDistance + 1, [a for a in newNodes]))

    return StartToFinish

    
def Solve(part):
    global GraphDict, visited, end
    total = 1 # Since we're multiplying, set our total to 1
    if part == 1:
        for region in Regions: # For each region
            StartingCoords = FindLetter("S", region) # Find the robots
            regionSum = 0
            for start in StartingCoords: # For each robot
                GraphDict = dict()
                visited = set()
                end = None
                Flood(region, start[0], start[1]) # Create a graph from the grid
                regionSum += Dijkstra(GraphDict, start)[end] # Then use Dijkstra to find the distance between the start and end
            total *= regionSum
    elif part == 2:
        for region in Regions:
            StartingCoords = FindLetter("S", region)
            regionSum = 0
            regionDicts = [] # The dictionary for each piece of a region
            HeurDicts = [] # The dictionary of the distance from the shelter to each position
            endCoords = [] # The coordinates of all the shelters
            for i in range(len(StartingCoords)):
                GraphDict = dict()
                visited = set()
                end = None
                Flood(region, StartingCoords[i][0], StartingCoords[i][1]) # Same as above, creat a graph from the grid
                HeurDicts.append(Dijkstra(GraphDict, StartingCoords[i])) # Our distances are our heuristic
                regionDicts.append(GraphDict) # Add the Graph for this segment to this region's dicts
                endCoords.append(end)
        
            total *= AStar(endCoords, HeurDicts, regionDicts, StartingCoords) # Complete an A* using our information

    print(total)


Solve(1)
Solve(2)