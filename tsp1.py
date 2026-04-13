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

def sovetsphillclimbing (cities,distances):
    currentroute=list(cities)
    random.shuffle(currentroute)

    currentdistance= calculatetotaldistance (currentroute,distances)
    print(f"Start: {'->'.join(currentroute)} -> {currentroute[0]},Distance:{currentdistance}")
    step=1
    while True:
        neighbours=getneighbour(currentroute)
        neighbourdistance= calculatetotaldistance(neighbours,distances)

        bestneighbour= None
        bestneighbourdistance= float('inf')


        if neighbourdistance < bestneighbourdistance:
            bestneighbour=neighbours
            bestneighbourdistance=neighbourdistance
        
        if neighbourdistance >= bestneighbourdistance:
            print("Target Reached")
            break
        print(f"")

        currentroute=bestneighbour
        currentdistance=bestneighbourdistance

        return currentroute,currentdistance

