import copy
class BLOCK():
    def __init__(self):
        self.state = 1
        self.mark = False

class MODULE():
    def __init__(self,xcoord,ycoord,pathlist):
        self.xcoord = xcoord
        self.ycoord = ycoord
        self.pathlist = pathlist

def clean_map(blocklist):
    for row in blocklist:
        for block in blocklist[row]:
            blocklist[row][block].mark = False
            blocklist[row][block].state = 1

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

def propagate(blocklist,modulelist,corners):
    newmodulelist = []
    for module in modulelist:
        x = module.xcoord
        y = module.ycoord
        directions = []
        directions.append((x+1,y))
        directions.append((x-1,y))
        directions.append((x,y+1))
        directions.append((x,y-1))
        if corners == True:
            directions.append((x+1,y+1))
            directions.append((x+1,y-1))
            directions.append((x-1,y+1))
            directions.append((x-1,y-1))
        for direct in directions:
            x,y = direct
            if blocklist.get(x) != None:
                if blocklist[x].get(y) != None:
                    if blocklist[x][y].mark != True:
                        newmodulelist.append(MODULE(x,y,copy.deepcopy(module.pathlist)))
    modulelist = newmodulelist
    return modulelist

def return_solved(modulelist,solved,x,y,pathlist):
    for item in modulelist:
        if item.xcoord == x:
            if item.ycoord == y:
                pathlist = item.pathlist
    solved = True
    return solved, pathlist

def check_solve(blocklist,modulelist,solved,pathlist):
    for x in blocklist:
        for y in blocklist[x]:
            if blocklist[x][y].state == 3:
                if blocklist[x][y].mark == True:
                    solved, pathlist = return_solved(modulelist,solved,x,y,pathlist)
    return solved, pathlist

def mark_blocks(blocklist,modulelist,solved,pathlist):
    for item in modulelist:
        x,y = item.xcoord,item.ycoord
        blocklist[x][y].mark = True
        item.pathlist.append((x,y))
    solved, pathlist = check_solve(blocklist,modulelist,solved,pathlist)
    return solved, pathlist

def create_map(blocks:list):
    blockmap = {}
    for block in blocks: #each 'block' is actually just a coordinate pair (i.e.(12,34))
        if blockmap.get(block[0]) == None:
            blockmap.update({block[0]:{}})
        x = blockmap.get(block[0])
        if x.get(block[1]) == None:
            x.update({block[1]:BLOCK()})
    return blockmap

def findpath(blocklist,starts:list,ends:list,corners:bool):
    modulelist = []
    pathlist = None
    solved = False
    clean_map(blocklist)
    set_points(blocklist,starts,ends)
    spawn_modules(blocklist,modulelist)
    mark_blocks(blocklist,modulelist,solved,pathlist)
    while solved == False:
        modulelist = propagate(blocklist,modulelist,corners)
        solved, pathlist = mark_blocks(blocklist,modulelist,solved,pathlist)
    return pathlist


"""
Note
Seperate the function of creating a module and marking each square; intergrate the win-check function into the mark function.
"""