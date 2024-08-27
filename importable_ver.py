class BLOCK():
    def __init__(self):
        self.state = 1
        self.mark = False

class MODULE():
    def __init__(self,xcoord,ycoord,pathlist):
        self.xcoord = xcoord
        self.ycoord = ycoord
        self.pathlist = pathlist

def create_blocks(blocklist,blocks):
    for block in blocks: #each 'block' is actually just a coordinate pair (i.e.(12,34))
        if blocklist.get(block[0]) == None:
            blocklist.update({block[0]:{}})
        x = blocklist.get(block[0])
        if x.get(block[1]) == None:
            x.update({block[1]:BLOCK()})
    return blocklist

def set_points(blocklist,starts,ends):
    for item in starts:
        blocklist[item[0]][item[1]].state = 2
    for item in ends:
        blocklist[item[0]][item[1]].state = 3
    return blocklist

def spawn_modules(blocklist,modulelist):
    for x in blocklist:
        for y in blocklist[x]:
            if blocklist[x][y].state == 2:
                modulelist.append(MODULE(x,y,[]))
    return modulelist

def propagate(blocklist,modulelist,newmodulelist):
    pass

def check_solve():
    pass

def mark_blocks():
    check_solve()
    pass

def findpath(blocks:list,starts:list,ends:list,corners:bool):
    blocklist = {}
    modulelist = []
    newmodulelist = []
    solved = False
    create_blocks(blocklist,blocks)
    set_points(blocklist,starts,ends)
    spawn_modules(blocklist,modulelist)
    mark_blocks()
    while solved == False:
        propagate(blocklist,modulelist,newmodulelist)
        mark_blocks()

    #debug printing
    for item in modulelist:
        pass
    for item in blocklist.values():
        for i in item.values():
            pass

"""
Note
Seperate the function of creating a module and marking each square; intergrate the win-check function into the mark function.
"""