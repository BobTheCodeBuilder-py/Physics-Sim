import pygame as pg
import random as rd

def setup(fps):
    global clock, FPS
    clock = pg.time.Clock()
    FPS = fps
    pg.init()
    print("debug: init")
    print("debug: clock.setup")
    print(f"debug: FPS={FPS}")


def get_display_proportions():
    ls = pg.display.get_desktop_sizes()
    x, y = ls[0]
    while y > 0:
        r = x % y
        x = y
        y = r
    a, b = ls[0]
    propX = a//x
    propY = b//x
    return(propX, propY)

def is_event_quit():
    quit_event = "debug: event.quit"
    quit = False
    for event in pg.event.get():
        if event.type == pg.QUIT:
            quit = True
            print(quit_event)
            break
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                quit = True
                print(quit_event)
                break
    return(quit)

def calc_display_size(size_scalar):
    if size_scalar < 10:
        size_scalar = 10
    if size_scalar > 90:
        size_scalar = 90
    x, y = get_display_proportions()
    size = (x*size_scalar, y*size_scalar)
    return(size)

def init_display(size_scalar, caption):
    global window, SIZE
    SIZE = calc_display_size(size_scalar)
    window = pg.display.set_mode(calc_display_size(size_scalar))
    pg.display.set_caption(caption)
    print("debug: display_size:", calc_display_size(size_scalar))
    print("debug: display_caption:", caption)

def tick_display():
    pg.display.update()
    clock.tick(FPS)

def keyboard_input():
    global keyX, keyY, arrowX, arrowY, space, shift
    keys = pg.key.get_pressed()
    keyX = (keys[pg.K_d] - keys[pg.K_a])*1
    keyY = (keys[pg.K_w] - keys[pg.K_s])*1
    arrowX = (keys[pg.K_RIGHT] - keys[pg.K_LEFT])*1
    arrowY = (keys[pg.K_UP] - keys[pg.K_DOWN])*1
    space = (keys[pg.K_SPACE])*1
    shift = (keys[pg.K_LSHIFT])*1

def erase_all():
    window.fill((255, 255, 255))


# main code:
class Ball:
    def __init__(self, x, y, vx, vy, rad):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.rad = rad

    def setc(self, x, y):
        self.x = x
        self.y = y

    def setv(self, vx, vy):
        self.x = vx
        self.y = vy

    def getc(self):
        return(self.x, self.y)

    def getv(self):
        return(self.vx, self.vy)

def config(): #config values for physics simulation
    global BALL_SIZE, GRAVITY, DAMPEN, BOUNCE, SUB_STEPS #simulation steps every frame
    BALL_SIZE = 100
    GRAVITY = 0.6
    DAMPEN = 0.999
    BOUNCE = 0.95
    SUB_STEPS = 1

def create_balls(number): #init ball position and velocity
    global BX, BY, VX, VY
    BX, BY, VX, VY = [], [], [], []
    for _ in range(number):
        BX.append(rd.randrange(50, SIZE[0]-50))
        BY.append(rd.randrange(50, SIZE[1]-50))
        VX.append(rd.randrange(-4, 4, 0.1))
        VY.append(rd.randrange(-2, 2, 0.1))

config()
setup(60) #fps value
init_display(80, "Game") #size and caption setup; the size value works as a scalar, the code gets the screen resolution (eg: 16:9), then that resulution is scaled up by the scalar; note that the scalar has an lower and upper limit that is hardcoded and cannot be changed.(10 < size_scalar < 90)
while not is_event_quit(): #mainloop;
    erase_all() #fills the window with white; will do more things in the future;
    

    tick_display() #update display and clock.tick
