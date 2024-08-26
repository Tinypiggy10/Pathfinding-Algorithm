import pygame, time, copy
from pygame.locals import QUIT

#initiates
pygame.init()
pygame.font.init()
font = pygame.font.SysFont('default', 20)
WIN = pygame.display.set_mode((1440, 777))
gamestate = 'begin'
frametarget = 3
FPS_GOAL = 60
CURR_FPS = 60
spawning = False
use_corners = False
active = False
blocklist = []
module_list = []
new_module_list = []

#defining classes
class BLOCK():
    def __init__(self, x, y, x_coord, y_coord):
        self.wid = 10
        self.hei = 10
        self.x = x
        self.y = y
        self.x_coord = x_coord
        self.y_coord = y_coord
        self.rect = pygame.Rect(x,y,self.wid,self.hei)
        self.col = (100,100,100)
        self.state = 0
        self.mark = False

    def updatecol(self):
        if self.state == 0:
            self.col = (100,100,100)
        if self.state == 1:
            self.col = (200,200,200)
        if self.state == 2:
            self.col = (150,150,200)
        if self.state == 3:
            self.col = (150,200,150)

    def drawself(self):
        pygame.draw.rect(WIN,self.col,self.rect)
        

class MODULE():
    def __init__(self, x_coord, y_coord, pathlist):
        self.x_coord = x_coord
        self.y_coord = y_coord
        self.xpos = self.x_coord*11 + 36
        self.ypos = self.y_coord*11 + 34
        self.wid = 4
        self.hei = 4
        self.col = (150,150,50)
        self.pathlist = pathlist
        self.rect = pygame.Rect(self.xpos,self.ypos,self.wid,self.hei)
        blocklist[self.y_coord][self.x_coord].mark = True
        #blocklist[self.y_coord][self.x_coord].col = (250,50,50)
        if blocklist[self.y_coord][self.x_coord].state == 3:
            complete_path(self.pathlist)
        else:
            self.pathlist.append((self.x_coord,self.y_coord))

    def propagate(self):
        direct_list = []
        direct_list.append(blocklist[self.y_coord + 1][self.x_coord])
        direct_list.append(blocklist[self.y_coord - 1][self.x_coord])
        direct_list.append(blocklist[self.y_coord][self.x_coord + 1])
        direct_list.append(blocklist[self.y_coord][self.x_coord - 1])
        if use_corners == True:
            direct_list.append(blocklist[self.y_coord + 1][self.x_coord + 1])
            direct_list.append(blocklist[self.y_coord - 1][self.x_coord + 1])
            direct_list.append(blocklist[self.y_coord + 1][self.x_coord - 1])
            direct_list.append(blocklist[self.y_coord - 1][self.x_coord - 1])
        for item in direct_list:
            if active == True:
                if item.state != 0:
                    if item.mark == False:
                        new_module_list.append(MODULE(item.x_coord,item.y_coord,copy.deepcopy(self.pathlist)))
                        #new_module_list.append(MODULE(item.x_coord,item.y_coord,self.pathlist))

    def updateself(self):
        self.xpos = self.x_coord*11 + 36
        self.ypos = self.y_coord*11 + 34
        self.rect = pygame.Rect(self.xpos,self.ypos,self.wid,self.hei)

    def drawself(self):
        pygame.draw.rect(WIN,self.col,self.rect)


class BRUSH():
    def __init__(self):
        self.type = 1
        self.x = 0
        self.y = 0
        self.wid = 5
        self.hei = 5
        self.rect = pygame.Rect(self.x,self.y,self.wid,self.hei)
        self.col = (200,200,100)
    
    def update(self):
        x,y = pygame.mouse.get_pos()
        self.x = x - self.wid/2
        self.y = y - self.hei/2
        self.rect = pygame.Rect(self.x,self.y,self.wid,self.hei)

    def convert(self,item):
        if self.type == 0:
            item.state = 0
            item.col = (100,100,100)
        if self.type == 1:
            item.state = 1
            item.col = (200,200,200)
        if self.type == 2:
            item.state = 2
            item.col = (150,150,200)
        if self.type == 3:
            item.state = 3
            item.col = (150,200,150)
    
    def drawself(self):
        pygame.draw.rect(WIN,self.col,self.rect)


def createblocks():
    for i in range(65):
        y = i*11 + 31
        row = []
        for x in range(125):
            ypos = y
            xpos = x*11+33
            row.append(BLOCK(xpos,ypos,x,i))
        blocklist.append(row)


def spawn_modules():
    for row in blocklist:
        for block in row:
            if block.state == 2:
                module_list.append(MODULE(block.x_coord,block.y_coord,[]))


def reset_blocks():
    for row in blocklist:
        for block in row:
            block.updatecol()


def begin_run():
    global active
    reset_blocks()
    spawn_modules()
    active = True


def run_status():
    global active, blocklist, module_list, new_module_list
    if module_list == []:
        active = False
        for row in blocklist:
            for block in row:
                block.mark = False
        module_list = []
        new_module_list = []


def complete_path(pathlist):
    global module_list, new_module_list, active, blocklist
    pathlist.remove(pathlist[0])
    for coord in pathlist:
        blocklist[coord[1]][coord[0]].col = (200,100,100)
    module_list = []
    new_module_list = []
    run_status()

def input(event):
    global spawning, module_list, frametarget, use_corners
    if pygame.mouse.get_pressed() == (True,False,False):
        for row in blocklist:
            for item in row:
                if brush.rect.colliderect((item.rect)):
                    brush.convert(item)
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_r:
            for row in blocklist:
                for item in row:
                    item.state = 0
                    item.col = (100,100,100)
                    item.mark = False
            module_list = []

        if active == False:
            if event.key == pygame.K_SPACE:
                begin_run()

        if event.key == pygame.K_q:
            frametarget -= 1
            if frametarget <= 0:
                frametarget = 5
            new_framerate()
        if event.key == pygame.K_e:
            frametarget += 1
            if frametarget > 5:
                frametarget = 1
            new_framerate()
        if event.key == pygame.K_c:
            if use_corners == False:
                use_corners = True
            else:
                use_corners = False

        if event.key == pygame.K_0:
            brush.type = 0
        if event.key == pygame.K_1:
            brush.type = 1
        if event.key == pygame.K_2:
            brush.type = 2
        if event.key == pygame.K_3:
            brush.type = 3


def run_step():
    global module_list, new_module_list
    new_module_list = []
    for module in module_list:
        module.propagate()
    module_list = new_module_list


def update():
    for module in module_list:
        module.updateself()
    brush.update()


def new_framerate():
    global FPS_GOAL
    if frametarget == 1:
        FPS_GOAL = 1
    elif frametarget == 2:
        FPS_GOAL = 10
    elif frametarget == 3:
        FPS_GOAL = 30
    elif frametarget == 4:
        FPS_GOAL = 60
    elif frametarget == 5:
        FPS_GOAL = 120


def draw_window():
    WIN.fill((50,50,50))
    for row in blocklist:
        for item in row:
            item.drawself()
    for module in module_list:
        module.drawself()
    brush.drawself()
    pygame.display.update()


createblocks()
brush = BRUSH()

clock = pygame.time.Clock()

while gamestate != 'quit':
    start_time = time.time()
    clock.tick(CURR_FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gamestate = 'quit'
        input(event)
    if active == True:
        run_step()
        run_status()
    update()
    draw_window()
    actual_fps = (1.0 / (time.time() - start_time))
    CURR_FPS = CURR_FPS * FPS_GOAL/actual_fps
