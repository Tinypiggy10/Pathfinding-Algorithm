class BLOCK():
    def __init__(self):
        self.state = 1
        self.mark = False

class MODULE():
    def __init__(self):
        self.xcoord = None
        self.ycoord = None
        self.pathlist = None

def create_blocks(blocklist,blocks):
    for block in blocks: #each 'block' is actually just a coordinate pair (i.e.(12,34))
        if blocklist.get(block[0]) == None:
            blocklist.update({block[0]:{}})
        row = blocklist.get(block[0])
        if row.get(block[1]) == None:
            row.update({block[1]:BLOCK()})
    return blocklist

def set_points(blocklist,starts,ends):
    for item in starts:
        blocklist[item[0]][item[1]].state = 2
    for item in ends:
        blocklist[item[0]][item[1]].state = 3
    return blocklist

def spawn_modules(blocklist):
    for dictionary in blocklist.values():
        for block in dictionary.values():
            if block.state == 2:
                #SPAWN A MODULE AT THIS LOCATION
                pass

def propagate():
    pass

def findpath(blocks:list,starts:list,ends:list,corners:bool):
    blocklist = {}
    create_blocks(blocklist,blocks)
    set_points(blocklist,starts,ends)
    spawn_modules(blocklist)

    #debug printing
    for item in blocklist.values():
        for i in item.values():
            pass

"""
Note
Make a system based on a nested dictionary rather than a nested list, and rather than indexing the list,
search via keys in the dictionary by coordinate, which allows for a default return value if no object is found.
"""