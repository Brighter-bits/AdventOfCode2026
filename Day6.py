import os
from pathlib import Path
from collections import defaultdict
import heapq
from itertools import product
from math import sqrt
os.chdir(Path(__file__).parent)

with open("input6.txt") as f: 
    inp = list(map(lambda x: x.replace("\n", ""), f.readlines()))
    grid = defaultdict(list)
    for line in inp:
        start, ends = line.split("-")
        ends = list(map(int, ends.split(",")))
        start = [int(start)] + ends
        for i in range(1, len(start)):
            grid[start[0]].append(start[i])
            grid[start[i]].append(start[0])


    for key in grid.keys():
        grid[key] = list(set(grid[key]))


def Dijkstra(connections, start) -> dict: # YAY!
    distances = {node:float("infinity") for node in connections.keys()}
    distances[start] = 0
    queue = []
    heapq.heappush(queue, (0, start))
    while queue:
        newDistance, node = heapq.heappop(queue)
        if newDistance > distances[node]:
            continue
        for adjacent in connections[node]:
            distanceSum = newDistance + 1
            if distanceSum < distances[adjacent]:
                distances[adjacent] = distanceSum
                heapq.heappush(queue, (distanceSum, adjacent))
    return distances

def FindAllPossibleCoords(coord, distance):
    x0 = coord[0]
    y0 = coord[1]
    newCoords = set()
    for x1, y1 in product(range(-distance, distance + 1), range(-distance, distance + 1)):
        if abs(x1) + abs(y1) == distance:
            newCoords.add((x0 + x1, y0 + y1))
    return newCoords

coords = [(47, 30), (29, 59), (56, 35)]

def Solve(part):
    global visitedCoords
    corners = list(map(lambda x: x[0], sorted(list(grid.items()), key=lambda x: len(x[1]))[:4]))
    sideLength = int(sqrt(len(grid)))
    if part == 1:
        lengths = [Dijkstra(grid, corners[i]) for i in range(4)]
        for key in grid.keys():
            if all(lengths[a][key] == sideLength - 1 for a in range(4)) and len(grid[key]) == 4:
                print(key)
    elif part == 2:
        lengths = [Dijkstra(grid, i)[2026] for i in range(1, 4)]
        possibleSets: list[set] = []
        for i in range(3):
            distance = lengths[i]
            possibleSets.append(FindAllPossibleCoords(coords[i], distance))
        possibleLocations = possibleSets[0] & possibleSets[1] & possibleSets[2]
        print(possibleLocations)
    
        
Solve(1)
Solve(2)