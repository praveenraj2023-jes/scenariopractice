import heapq

def heuristicfunction (a,b,target):
    if (a==target) or (b==target):
        return 0
    return 1

def solvewaterjug(capacitya,capacityb,target):
    openlist=[]
    startstate=(0,0)
    gscore=0
    fscore= gscore + heuristicfunction(0,0,target)
    heapq.heappush(fscore,gscore,startstate,[startstate])
    visited=set()

    while openlist:
        f,g,startstate,path =heapq.heappop(openlist)
        startstate=a,b
        if (a==target) or (b==target):
            return 0
        return 1
    
