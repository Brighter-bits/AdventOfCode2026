import os
from pathlib import Path
import heapq
from collections import defaultdict
os.chdir(Path(__file__).parent)

with open("input10.txt") as f:
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))
    newRegion = []
    Regions = []
    for line in inp:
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

def Flood(inp, x, y): # A simple floodfill algorithm that returns all the coordinates of each block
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
    paths = {node: start for node in connections.keys()}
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
                paths[adjacent] = (*paths[node], adjacent)
                heapq.heappush(queue, (distanceSum, adjacent)) # add it to the heapq to be recalculated
    for node in paths.keys():
        paths[node] = ((paths[node][0], paths[node][1]), *paths[node][2:])
    return distances, paths

def GetHeuristic(coords, HeurDicts):
    total = []
    for i in range(len(coords)):
        total.append(HeurDicts[i][coords[i]])
    return max(total)

def LTS(list):
    string = ""
    for part in list:
        for piece in part:
            string += str(piece) + "|"
        string = string[:-1]
        string += ","
    return string[:-1]

def STL(string):
    list2 = string.split(",")
    list2 = list(map(lambda x: x.split("|"), list2))
    return list2

def ApplyDirection(dir, robots):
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
    Distances = defaultdict(lambda: float("inf"))

    import heapq
    queue = []

    heapq.heappush(queue, (GetHeuristic(startPoints, HeurDicts), 0, [a for a in startPoints]))
    StartToFinish = None
    Visited = set() 
    while queue:
        CHeuristic, CDistance, CNodes = heapq.heappop(queue)
        if CNodes == endPoints:
            StartToFinish = CDistance
            break

        if CDistance > Distances[LTS(CNodes)]:
            continue
        
        Visited.add(LTS(CNodes))

        for dir in "udlr":
            newNodes = ApplyDirection(dir, CNodes)
            for i in range(len(newNodes)):
                if newNodes[i] not in GraphDicts[i]:
                    newNodes[i] = UndoDirection(dir, newNodes[i])
            if LTS(newNodes) in Visited:
                continue
            if CDistance + 1 < Distances[LTS(newNodes)]:
                Distances[LTS(newNodes)] = CDistance + 1
                heapq.heappush(queue, (GetHeuristic(newNodes, HeurDicts) + CDistance, CDistance + 1, [a for a in newNodes]))

    return StartToFinish
    

def Solve(part):
    global GraphDict, visited, end
    total = 1
    if part == 1:
        for region in Regions:
            StartingCoords = FindLetter("S", region)
            regionSum = 0
            for start in StartingCoords:
                GraphDict = dict()
                visited = set()
                end = None
                Flood(region, start[0], start[1])
                regionSum += Dijkstra(GraphDict, start)[0][end]
            total *= regionSum
    elif part == 2:
        for region in Regions:
            StartingCoords = FindLetter("S", region)
            regionSum = 0
            paths = []
            regionDicts = []
            HeurDicts = []
            endCoords = []
            for i in range(len(StartingCoords)):
                GraphDict = dict()
                visited = set()
                end = None
                Flood(region, StartingCoords[i][0], StartingCoords[i][1])
                newHeur, newPath = Dijkstra(GraphDict, StartingCoords[i])
                paths.append([])
                offset = StartingCoords[i][0]
                for point in newPath[end]:
                    paths[-1].append((point[0] - offset, point[1]))

                normalisedHeur = dict()
                for key in newHeur.keys():
                    normalisedHeur[(key[0] - offset, key[1])] = newHeur[key]
                HeurDicts.append(normalisedHeur)
                
                normalisedDict = dict()
                for key in GraphDict:
                    points = GraphDict[key]
                    points = list(map(lambda x: (x[0] - offset, x[1]), points))
                    normalisedDict[(key[0] - offset, key[1])] = points
                regionDicts.append(normalisedDict)

                endCoords.append((end[0] - offset, end[1]))

                StartingCoords[i] = (StartingCoords[i][0] - offset, StartingCoords[i][1])
        
            total *= AStar(endCoords, HeurDicts, regionDicts, StartingCoords)

    print(total)




Solve(1)
Solve(2)