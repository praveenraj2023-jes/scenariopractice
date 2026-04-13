import random
def calculatetotaldistance (route,distances):
    total=0
    for i in range(len(route)-1):
        currentcity=route[i]
        nextcity=route[i+1]
        total += distances[currentcity][nextcity]
    lastcity=route[-1]
    firstcity=route[0]
    total += distances[lastcity][firstcity]
    return total
def getneighbours(route):
    neighbours=[]
    for i in range(len(route)):
        for j in range (i+1,len(route)):
            neighbour=route.copy()
            neighbour [i],neighbour[j] = neighbour[j],neighbour[i]
            neighbours.append(neighbour)

    return neighbour