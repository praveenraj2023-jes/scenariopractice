import heapq

def heuristic(a,b,target):
    if a==target or b==target:
        return 0
    return 1

def solvewaterjufastar(capacitya,capacityb,target):
    openlist=[]
    currentstate=(0,0)
    gscore=0
    fscore=0
    