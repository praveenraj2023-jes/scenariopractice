import random
def calculatetotaldistance (route,distances):
    total=0
    for i in range (len(route)-1):
        currentcity=route[i]
        nextcity=route[i+1]
        total += distances[currentcity][nextcity]
    lastcity=route[-1]
    firstcity=route[0]
    total += distances[lastcity][firstcity]
    return total

def getneighbour(route):
    neighbours=[]
    for i in range(len(route)):
        for j in range (i+1,len(route)):
            neighbour=route.copy()
            neighbour[i],neighbour[j]=neighbour[j],neighbour[i]
            neighbours.append(neighbour)
    return neighbours

def solvetsphillclimbing(cities,distances):
    currentroute=list(cities)
    random.shuffle(currentroute)
    currentdistance=calculatetotaldistance(currentroute,distances)
    step=1
    while True:
        neighbours=getneighbour(currentroute)
        bestneighbour=None
        bestneighbourdistance=float ('inf')
        for neighbour in neighbours:
            neighbourdistance=calculatetotaldistance(neighbour,distances)
            if neighbourdistance<bestneighbourdistance:
                bestneighbour=neighbour
                bestneighbourdistance=neighbourdistance
        if bestneighbourdistance>=neighbour:
            print ("local minimum reached")
            break
        currentroute=bestneighbour
        currentdistance=bestneighbourdistance
        step +=1
        return currentroute,currentdistance