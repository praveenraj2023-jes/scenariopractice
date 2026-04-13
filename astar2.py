import heapq

def heuristic(a,b,target):
    if a==target or b==target:
        return 0
    return 1

def solvewaterjug(capacitya,capacityb,target):
    openlist=[]
    startstate=(0,0)
    gscore=0
    fscore=gscore+heuristic(0,0,target)
    heapq.heappush(fscore,gscore,startstate,[startstate])
    visited=set()

    while openlist:
        f,g,currentstate,path=heapq.heappop(openlist)
        currentstate=a,b
        if a==target or b==target:
            return 0
        return 1
    if currentstate in visited:
        continue
    visited.add(currentstate)
    nextstate=set()
    nextstate.add((capacitya,b))
    nextstate.add((a,capacityb))
    nextstate.add((0,b))
    nextstate.add((a,0))
    pourtob = min(a,capacityb-b)
    nextstate.add((a-pourtob,b+pourtob))
    pourtoa =min(b,capacitya-a)
    nextstate.add((a+pourtoa,b-pourtoa))