import os
from pathlib import Path
import heapq
from itertools import product
from functools import cache
os.chdir(Path(__file__).parent)
Entrances = {}
class RoomInfo:
    def __init__(self):
        self.Name = None
        self.recursiveLayout = None
        self.mundaneLayout = None
    def __hash__(self): # For caching
        return ord(self.Name)

with open("input12.txt") as f:
    roomDict: dict[str, RoomInfo] = dict()
    rooms:dict[str, RoomInfo] = dict()
    inp = f.read().split("\n\n")

def Flood(Grid, x, y): # A simple floodfill algorithm that returns all the coordinates of each block
    global visited, GraphDict
    if (x, y) in visited:
        return
    visited.add((x, y))
    GraphDict[(x, y)] = []

    if x + 1 < len(Grid[0]) and Grid[y][x+1] != "#":
        GraphDict[(x, y)].append((x+1, y))
        Flood(Grid, x+1, y)
    if x - 1 >= 0 and Grid[y][x-1] != "#":
        GraphDict[(x, y)].append((x-1, y))
        Flood(Grid, x-1, y)
    if y + 1 < len(Grid) and Grid[y+1][x] != "#":
        GraphDict[(x, y)].append((x, y+1))
        Flood(Grid, x, y+1)
    if  y - 1 >= 0 and Grid[y-1][x] != "#":
        GraphDict[(x, y)].append((x, y-1))
        Flood(Grid, x, y-1)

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

def WeightedDijkstra(connections, start) -> dict: # YAY!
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
            if adjacent not in distances:
                continue
            distanceSum = newDistance + connections[node][adjacent] # Move one space
            if distanceSum < distances[adjacent]: # And for each adjacent node it's shorter for
                distances[adjacent] = distanceSum # set the new shortest route
                heapq.heappush(queue, (distanceSum, adjacent)) # add it to the heapq to be recalculated
    return distances

@cache
def SolveLevelN(room:RoomInfo, Level, dir):
    """
    A recursive algorithm to find the distance between the "sides" of a square N Levels of abstraction high
    """
    global roomDict
    if Level == 0:
        return roomDict[room.Name][dir] # at the lowest level, we have the mundane map, which we've calculated the distance to the corners of.
    Graph = dict()
    for x, y in product(range(len(room.recursiveLayout[0])), range(len(room.recursiveLayout))): # For every square
        for direction in "udlr": # For every side of the square (because each side has one optimal entrance/exit)
            InternalDistances = SolveLevelN(rooms[room.recursiveLayout[y][x]], Level-1, direction) # Go down an abstraction level and solve that square
            allDistances = {(x, y, key): dist for key, dist in InternalDistances.items()}  # COPY THE DICT SO THAT WE DON'T GET CACHING PROBLEMS

            match direction: # Add on the movement to the next square
                case "u":
                    if y - 1 >= 0:
                        allDistances[(x, y-1, "d")] = 1
                case "d":
                    if y + 1 < len(room.recursiveLayout):
                        allDistances[(x, y+1, "u")] = 1
                case "l":
                    if x - 1 >= 0:
                        allDistances[(x-1, y, "r")] = 1
                case "r":
                    if x + 1 < len(room.recursiveLayout[0]):
                        allDistances[(x+1, y, "l")] = 1

            Graph[(x, y, direction)] = dict(allDistances) # Add those to the graph


    distances = WeightedDijkstra(Graph, (*Entrances[dir], dir)) # Find the shortest distance to everywhere
    others = "udlr".replace(dir, "")
    answer = {}
    for dir2 in others: # Get the distance to the sides
        if (*Entrances[dir2], dir2) in distances and distances[(*Entrances[dir2], dir2)] != float("inf"):
            answer[dir2] = distances[(*Entrances[dir2], dir2)]

    return answer


def Solve():
    global GraphDict, visited, Entrances, roomDict
    for i in range(0, len(inp), 3): # Turn each of the plans into the RoomInfo class
        newRoom = RoomInfo()
        newRoom.Name = inp[i].replace("Room \"", "").replace("\":", "").replace("\n", "")
        newRoom.recursiveLayout = [a for a in inp[i+1].split("\n") if a != ""]
        newRoom.mundaneLayout = [a for a in inp[i+2].split("\n") if a != ""]
        rooms[newRoom.Name] = newRoom

    height = len(rooms["T"].mundaneLayout) - 1 # Get the height of all of the squares.
    width = len(rooms["T"].mundaneLayout[0]) - 1
    Entrances = {"l": (0, height//2), "r": (width, height//2), "u": (width//2, 0), "d": (width//2, height)} # Calculate the location of the four entrances
    
    for room in rooms.values(): # Now for each mundane layout, compute the distance between each door and the doors it can reach. Then place these into a dictionary with the key being the direction.
        newRoomDict = dict()
        for dir in "udlr":
            GraphDict = dict()
            visited = set()
            Flood(room.mundaneLayout, *Entrances[dir])
            miniDistances = Dijkstra(GraphDict, Entrances[dir])
            others = "udlr".replace(dir, "")
            miniRoomDict = dict()

            for dir2 in others:
                if Entrances[dir2] in miniDistances:
                    miniRoomDict[dir2] = miniDistances[Entrances[dir2]]

            newRoomDict[dir] = miniRoomDict
        roomDict[room.Name] = newRoomDict # Append the room's four dictionaries to a main central dictionary
    print(SolveLevelN(rooms["T"], 9, "l")["r"]) # Get the distance from the left entrance to the right entrance of room T when we are 8 (+1) levels of abstraction up.
    
Solve()