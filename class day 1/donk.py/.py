from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random

app = Ursina()
window.color = color.rgb32(150, 190, 230)

# ---------- map ----------
Entity(model='plane', scale=60, collider='box', texture='white_cube',
       texture_scale=(30, 30), color=color.rgb32(150, 150, 150))

def wall(x, z, w, d, h=3, col=color.rgb32(120, 90, 70)):
    Entity(model='cube', position=(x, h / 2, z), scale=(w, h, d),
           color=col, collider='box')

for side in (-30, 30):
    wall(side, 0, 1, 60)
    wall(0, side, 60, 1)
for x, z in ((-10, -5), (10, -5), (0, 6), (-14, 12), (14, 12)):
    wall(x, z, 5, 2, 2.2)

# ---------- player ----------
player = FirstPersonController(position=(0, 0, -22), speed=8)

def box(parent, pos, size, col):
    return Entity(parent=parent, model='cube', position=pos, scale=size, color=col)

# big bright gun in your hands
gun = Entity(parent=camera, position=(0.5, -0.4, 1))
box(gun, (0, 0, 0), (0.18, 0.2, 0.7), color.orange)         # body
box(gun, (0, 0.03, 0.6), (0.09, 0.09, 0.55), color.black)   # barrel
box(gun, (0, 0.13, 0.8), (0.04, 0.12, 0.04), color.yellow)  # sight
box(gun, (0, -0.24, 0.12), (0.12, 0.35, 0.18), color.black).rotation_x = -20
box(gun, (0, -0.2, -0.22), (0.12, 0.25, 0.12), color.brown)  # grip
flash = box(gun, (0, 0.03, 0.95), (0.18, 0.18, 0.18), color.yellow)
flash.enabled = False

# ---------- screen text ----------
Entity(parent=camera.ui, model='quad', scale=0.008, color=color.red)  # crosshair
hud = Text(position=(-0.85, 0.47), scale=1.5, color=color.black)
message = Text(origin=(0, 0), scale=2.5, color=color.black)

health, ammo, score = 100, 30, 0
cooldown = 0
reloading = False
game_over = False
bots = []

# ---------- bots ----------
class Bot(Entity):
    def __init__(self, pos):
        super().__init__(position=pos)
        self.collider = BoxCollider(self, center=Vec3(0, 1.1, 0), size=Vec3(1, 2.2, 0.8))
        self.hp = 3
        self.wait = random.uniform(1.5, 3)
        self.side = random.choice((-1, 1))
        box(self, (-0.2, 0.4, 0), (0.3, 0.8, 0.3), color.black)
        box(self, (0.2, 0.4, 0), (0.3, 0.8, 0.3), color.black)
        self.torso = box(self, (0, 1.25, 0), (0.8, 0.9, 0.45), color.red)
        box(self, (0, 1.95, 0), (0.5, 0.5, 0.5), color.peach)
        box(self, (0.45, 1.25, 0.55), (0.2, 0.25, 1.2), color.yellow)  # gun
        box(self, (0.45, 1.05, 0.45), (0.15, 0.4, 0.2), color.black)

    def update(self):
        global health
        if game_over:
            return
        self.look_at_2d(player.position, 'y')
        eye = self.position + Vec3(0, 1.6, 0)
        target = player.position + Vec3(0, 1.6, 0)
        dist = distance(eye, target)
        blocked = raycast(eye, (target - eye).normalized(), distance=dist,
                          ignore=[player, *bots]).hit

        # walk closer, or sidestep when near or blocked
        move = self.forward if dist > 10 and not blocked else self.right * self.side
        start = self.position + Vec3(0, 1, 0)
        if raycast(start, move, distance=1, ignore=[player, self]).hit:
            self.side *= -1
        else:
            self.position += move * 2.5 * time.dt

        self.wait -= time.dt
        if self.wait <= 0 and not blocked:
            self.wait = random.uniform(1, 2.2)
            tracer(eye, target + Vec3(0, -0.4, 0), color.yellow)
            if random.random() < 0.6:
                health -= 8
                if health <= 0:
                    end_game('You lost')

def tracer(a, b, col):
    line = Entity(model=Mesh(vertices=[a, b], mode='line', thickness=3), color=col)
    destroy(line, delay=0.07)

def end_game(text):
    global game_over
    game_over = True
    player.speed = 0
    message.text = f'{text}\nPress Enter to play again'

def restart():
    global health, ammo, score, reloading, game_over
    for b in bots:
        destroy(b)
    bots.clear()
    health, ammo, score = 100, 30, 0
    reloading = game_over = False
    message.text = ''
    player.position = (0, 0, -22)
    player.speed = 8
    for x, z in ((-20, 20), (-8, 22), (0, 15), (8, 22), (20, 20)):
        bots.append(Bot((x, 0, z)))

def shoot():
    global ammo, score, cooldown
    ammo -= 1
    cooldown = 0.15
    flash.enabled = True
    invoke(setattr, flash, 'enabled', False, delay=0.05)
    gun.z = 0.9
    gun.animate_z(1, duration=0.1)

    hit = raycast(camera.world_position, camera.forward, distance=80, ignore=[player])
    if hit.hit and hit.entity in bots:
        bot = hit.entity
        bot.hp -= 1
        bot.torso.color = color.white
        invoke(setattr, bot.torso, 'color', color.red, delay=0.1)
        if bot.hp <= 0:
            bots.remove(bot)
            destroy(bot)
            score += 1
            if not bots:
                end_game('You win!')

def finish_reload():
    global ammo, reloading
    ammo = 30
    reloading = False

def input(key):
    global reloading
    if key == 'r' and not reloading and not game_over:
        reloading = True
        invoke(finish_reload, delay=1.5)
    if key == 'enter' and game_over:
        restart()
    if key == 'escape':
        mouse.locked = not mouse.locked

def update():
    global cooldown
    cooldown -= time.dt
    if held_keys['left mouse'] and cooldown <= 0 and ammo > 0 and not reloading and not game_over:
        shoot()
    status = 'Reloading...' if reloading else f'Ammo {ammo} (R to reload)'
    hud.text = f'Health {max(health, 0)}   {status}   Bots down {score}/5'

restart()
app.run()