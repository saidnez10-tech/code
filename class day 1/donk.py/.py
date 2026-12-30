from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import math, random

app = Ursina()
window.color = color.rgb32(140, 200, 255)

SIZE = 24  # world width: bigger means more lag
TYPES = {
    '1': ('Grass', color.rgb32(95, 175, 70)),
    '2': ('Dirt', color.rgb32(135, 95, 60)),
    '3': ('Stone', color.rgb32(140, 140, 145)),
    '4': ('Wood', color.rgb32(120, 80, 40)),
    '5': ('Leaves', color.rgb32(50, 125, 50)),
    '6': ('Sand', color.rgb32(225, 205, 140)),
}
selected = '1'

class Block(Button):
    def __init__(self, position, kind):
        super().__init__(parent=scene, model='cube', texture='white_cube',
                         position=position, color=TYPES[kind][1],
                         highlight_color=TYPES[kind][1].tint(0.15), collider='box')

def height(x, z):
    return int(2 + 1.6 * math.sin(x / 4) + 1.6 * math.cos(z / 5))

# ---------- world ----------
for x in range(SIZE):
    for z in range(SIZE):
        h = height(x, z)
        Block((x, h, z), '6' if h <= 0 else '1')
        Block((x, h - 1, z), '2')
        Block((x, h - 2, z), '3')

def tree(x, z):
    top = height(x, z)
    for y in range(1, 5):
        Block((x, top + y, z), '4')
    for dx in (-1, 0, 1):
        for dz in (-1, 0, 1):
            Block((x + dx, top + 5, z + dz), '5')
    Block((x, top + 6, z), '5')

for spot in ((4, 5), (18, 7), (7, 18), (19, 19), (13, 3)):
    tree(*spot)

start = Vec3(SIZE / 2, 12, SIZE / 2)
player = FirstPersonController(position=start)

hand = Entity(parent=camera.ui, model='cube', texture='white_cube', scale=0.18,
              position=(0.55, -0.32), rotation=(20, -35, 10), color=TYPES[selected][1])
hud = Text(position=(-0.87, 0.47), color=color.black)

def show_hud():
    names = '  '.join(f'{k}:{v[0]}' for k, v in TYPES.items())
    hud.text = f'Holding {TYPES[selected][0]}\n{names}\nLeft click: break   Right click: place'

def swing():
    hand.y = -0.38
    hand.animate_y(-0.32, duration=0.15)

def input(key):
    global selected
    if key in TYPES:
        selected = key
        hand.color = TYPES[key][1]
        show_hud()
    if key == 'escape':
        mouse.locked = not mouse.locked
    block = mouse.hovered_entity
    if not isinstance(block, Block) or distance(camera.world_position, block.position) > 7:
        return
    if key == 'left mouse down':
        destroy(block)
        swing()
    if key == 'right mouse down':
        spot = block.position + mouse.normal
        # do not place a block inside yourself
        inside = abs(spot.x - player.x) < 0.8 and abs(spot.z - player.z) < 0.8 \
            and -0.5 < spot.y - player.y < 2.2
        if not inside:
            Block(spot, selected)
            swing()

def update():
    if player.y < -15:  # fell off the world
        player.position = start

show_hud()
app.run()