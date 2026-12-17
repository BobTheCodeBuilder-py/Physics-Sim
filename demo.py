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

def get_max_display_scalar():
    ls = pg.display.get_desktop_sizes()
    x = ls[0][0]
    t = get_display_proportions()
    return(x//t[0])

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
    x, y = get_display_proportions()
    size = (x*size_scalar, y*size_scalar)
    return(size)

def init_display(size_scalar, caption):
    global window, SIZE
    if 10 < size_scalar < get_max_display_scalar()-10:
        SIZE = calc_display_size(size_scalar)
    else:
        SIZE = calc_display_size(get_max_display_scalar()-10)
    window = pg.display.set_mode(SIZE)
    pg.display.set_caption(caption)
    print("debug: display_size:", SIZE)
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

def mouse_pos():
    global mouse_x, mouse_y
    mouse_x, mouse_y = pg.mouse.get_pos()

def erase_all():
    window.fill((255, 255, 255))

# main code:
class Ball:
    def __init__(self, x, y, vx, vy, rad, color):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.rad = rad
        self.color = color

def new_ball(x, y, size):
    vx = rd.randrange(-4, 4)
    vy = rd.randrange(-2, 2)
    r, g, b = rd.randrange(0, 255), rd.randrange(0, 255), rd.randrange(0, 255)
    Balls.append(Ball(x, y, vx, vy, size, (r, g, b)))

def create_balls(number): #init ball position and velocity
    global Balls
    Balls = []
    for _ in range(number):
        x = rd.randrange(40, SIZE[0]-40)
        y = rd.randrange(40, SIZE[1]-40)
        new_ball(x, y, BALL_SIZE)

def draw_balls():
    for i in range(len(Balls)):
        ball = Balls[i]
        pg.draw.circle(window, ball.color, (ball.x, ball.y), ball.rad, 0)

def move_balls():
    for i in range(len(Balls)):
        ball = Balls[i]
        ball.vx = ball.vx * DAMPEN
        ball.vy = ball.vy * DAMPEN + GRAVITY/SUB_STEPS
        ball.x += ball.vx/SUB_STEPS
        ball.y += ball.vy/SUB_STEPS

def wall_collide_balls():
    for i in range(len(Balls)):
        ball = Balls[i]
        if ball.y+ball.rad > SIZE[1]:
            ball.y = SIZE[1]-ball.rad
            ball.vy = 0 - ball.vy
        if ball.y-ball.rad < 0:
            ball.y = ball.rad
            ball.vy = 0 - ball.vy
        if ball.x+ball.rad > SIZE[0]:
            ball.x = SIZE[0]-ball.rad
            ball.vx = 0 - ball.vx
        if ball.x-ball.rad < 0:
            ball.x = ball.rad
            ball.vx = 0 - ball.vx

def ball_collisions():
    for i in range(len(Balls)):
        ball1 = Balls[i]
        for j in range(i, len(Balls)):
            ball2 = Balls[j]
            dx = ball2.x - ball1.x
            dy = ball2.y - ball1.y
            distance = (dx*dx+dy*dy)**0.5
            if 0 < distance < ball1.rad+ball2.rad:
                nx = dx/distance
                ny = dy/distance
                overlap = (ball1.rad+ball2.rad-distance)/-2
                ball1.x += nx*overlap
                ball1.y += ny*overlap
                ball2.x -= nx*overlap
                ball2.y -= ny*overlap
                dvx = ball2.vx - ball1.vx
                dvy = ball2.vy - ball1.vy
                dot = BOUNCE*(dvx*nx + dvy*ny)
                if dot < 0:
                    ball1.vx += dot*nx
                    ball1.vy += dot*ny
                    ball2.vx -= dot*nx
                    ball2.vy -= dot*ny

def tick_balls():
    for _ in range(SUB_STEPS):
        move_balls()
        ball_collisions()
        wall_collide_balls()    

def config(): #config values for physics simulation
    global BALL_SIZE, GRAVITY, DAMPEN, BOUNCE, SUB_STEPS #simulation steps every frame
    BALL_SIZE = 50
    GRAVITY = 1
    DAMPEN = 0.999
    BOUNCE = 0.95
    SUB_STEPS = 2

#display setup
setup(30) #fps value
init_display(210, ">>>>>>>>>>>>>>>>>>>> Press Space or Shift <<<<<<<<<<<<<<<<<<<<<") #size and caption setup; the size value works as a scalar, the code gets the screen resolution (eg: 16:9), then that resulution is scaled up by the scalar; note that the scalar has an lower and upper limit that is hardcoded and cannot be changed.(10 < size_scalar < 90)
#ball setup
config()
create_balls(0)
while not is_event_quit(): #mainloop;
    keyboard_input()
    mouse_pos()
    if space == 1:
        new_ball(mouse_x, mouse_y, BALL_SIZE)
    if shift == 1:
        Balls = []
    erase_all() #fills the window with white; will do more things in the future;
    draw_balls()
    tick_balls()
    tick_display() #update display and clock.tick

pg.quit()