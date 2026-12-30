from ursina import *
import math, random, struct, wave
from pathlib import Path

app = Ursina()
window.color = color.rgb32(255, 170, 140)  # sunset sky
EDGE = 93

def make_sound(name, seconds, f, loop=False):
    path = Path(__file__).parent / f'city_{name}.wav'
    n = int(22050 * seconds)
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(22050)
        w.writeframes(b''.join(struct.pack('<h', int(9000 * f(i / 22050, i / n)))
                               for i in range(n)))
    return Audio(path.name, loop=loop, autoplay=False)

def sine(hz, t):
    return math.sin(math.tau * hz * t)

engine = make_sound('engine', 0.5, lambda t, p: 0.5 * sine(60, t) + 0.3 * sine(120, t), True)
siren = make_sound('siren', 1, lambda t, p: 0.4 * sine(700 if p < 0.5 else 950, t), True)
cash_sound = make_sound('cash', 0.2, lambda t, p: sine(900 if p < 0.5 else 1400, t) * (1 - p))
crash_sound = make_sound('crash', 0.3, lambda t, p: random.uniform(-1, 1) * (1 - p) ** 2)

def box(pos, size, col, parent=scene):
    return Entity(parent=parent, model='cube', position=pos, scale=size, color=col)

# ---------- city ----------
Entity(model='plane', scale=200, color=color.rgb32(65, 65, 75))
blocks = []
for i in range(-3, 3):
    for j in range(-3, 3):
        x, z = i * 30 + 15, j * 30 + 15
        blocks.append((x, z))
        box((x, 0.1, z), (21, 0.2, 21), color.rgb32(180, 175, 170))  # pavement
        h = random.randint(6, 26)
        col = random.choice(((240, 110, 160), (70, 190, 190), (250, 210, 120), (150, 130, 220)))
        box((x, h / 2, z), (18, h, 18), color.rgb32(*col))
        for y in range(3, h, 3):  # window bands
            box((x, y, z), (18.1, 0.9, 18.1), color.rgb32(50, 60, 90))

def blocked(x, z, r):
    if abs(x) > EDGE or abs(z) > EDGE:
        return True
    return any(abs(x - bx) < 9 + r and abs(z - bz) < 9 + r for bx, bz in blocks)

def make_car(col):
    car = Entity()
    box((0, 0.8, 0), (2.1, 0.7, 4), col, car)
    box((0, 1.4, -0.3), (1.9, 0.6, 2), color.rgb32(40, 50, 70), car)
    for x in (-1.05, 1.05):
        for z in (-1.3, 1.3):
            box((x, 0.4, z), (0.35, 0.8, 0.8), color.black, car)
    return car

person = Entity()
box((0, 0.45, 0), (0.6, 0.9, 0.35), color.rgb32(40, 60, 120), person)
box((0, 1.3, 0), (0.8, 0.8, 0.45), color.white, person)
box((0, 1.95, 0), (0.45, 0.45, 0.45), color.peach, person)

my_car = make_car(color.magenta)
traffic = []
for i in range(14):
    car = make_car(random.choice((color.azure, color.lime, color.orange, color.white)))
    car.along_x = i % 2 == 0
    car.way = random.choice((1, -1))
    lane = random.choice((-60, -30, 0, 30, 60)) + 2.5 * car.way
    start = random.uniform(-EDGE, EDGE)
    car.position = (start, 0, lane) if car.along_x else (lane, 0, start)
    car.rotation_y = (90 if car.along_x else 0) + (0 if car.way > 0 else 180)
    traffic.append(car)

marker = box((0, 15, 0), (1.5, 30, 1.5), color.yellow)
hud = Text(position=(-0.87, 0.47), scale=1.4, color=color.black)
message = Text(origin=(0, 0), y=0.2, scale=2, color=color.black)
cash, stars, calm, speed, hit_wait = 0, 0, 0, 0, 0
driving = False
police = []

def new_job():
    marker.x = random.choice((-90, -60, -30, 0, 30, 60, 90))
    marker.z = random.choice((-90, -60, -30, 0, 30, 60, 90))

def clear_police():
    global stars
    for p in police:
        destroy(p)
    police.clear()
    stars = 0
    siren.stop()

def add_star():
    global stars, calm
    calm = 0
    if stars >= 3:
        return
    if not stars:
        siren.play()
    stars += 1
    car = make_car(color.black)
    box((0, 1.85, -0.3), (1.2, 0.25, 0.4), color.red, car)
    car.position = (random.choice((-90, 90)), 0, random.choice((-60, 0, 60)))
    police.append(car)

def reset():
    global speed, driving
    speed, driving = 0, False
    engine.stop()
    clear_police()
    person.enabled = True
    person.position, my_car.position = (0, 0, -5), (3, 0, 0)
    person.rotation_y = my_car.rotation_y = 0
    new_job()

def input(key):
    global driving, speed
    if key != 'e':
        return
    if not driving and distance(person.position, my_car.position) < 4:
        driving, person.enabled = True, False
        engine.play()
    elif driving and abs(speed) < 3:
        side = my_car.position - my_car.right * 2.2
        if not blocked(side.x, side.z, 0.5):
            driving, speed, person.enabled = False, 0, True
            person.position = side
            engine.stop()

def update():
    global speed, cash, calm, hit_wait
    dt = min(time.dt, 0.05)
    hit_wait -= dt
    gas = held_keys['w'] - held_keys['s']
    steer = held_keys['d'] - held_keys['a']
    me = my_car if driving else person
    if driving:
        speed = clamp(speed + (gas * 18 - speed * 0.6) * dt, -10, 30)
        me.rotation_y += steer * 90 * dt * clamp(speed / 10, -1, 1)
        engine.pitch = 0.8 + abs(speed) / 25
    else:
        speed = gas * 7
        me.rotation_y += steer * 150 * dt
    new = me.position + me.forward * speed * dt
    if blocked(new.x, new.z, 1.2 if driving else 0.4):
        if driving and abs(speed) > 8:
            crash_sound.play()
        speed *= -0.3
    else:
        me.position = new

    for car in traffic:
        car.position += car.forward * 9 * dt
        if abs(car.x) > EDGE:
            car.x = -EDGE * car.way
        if abs(car.z) > EDGE:
            car.z = -EDGE * car.way
        if hit_wait <= 0 and distance(car.position, me.position) < 2.8:
            hit_wait, speed = 2, -speed * 0.4
            crash_sound.play()
            if driving:
                add_star()

    nearest = 999
    for p in police:
        gap = me.position - p.position
        nearest = min(nearest, gap.length())
        step = gap.normalized() * 14 * dt
        for move in (step, Vec3(math.copysign(14 * dt, step.x), 0, 0),
                     Vec3(0, 0, math.copysign(14 * dt, step.z))):
            if not blocked(p.x + move.x, p.z + move.z, 1):
                p.position += move
                p.look_at_2d(p.position + move, 'y')
                break
    if police:
        calm = calm + dt if nearest > 35 else 0
        if calm > 10:
            clear_police()
            message.text = 'You got away!'
            invoke(setattr, message, 'text', '', delay=2)
        elif nearest < 2.8:
            cash = max(cash - 300, 0)
            reset()
            message.text = 'Busted! -$300'
            invoke(setattr, message, 'text', '', delay=2)
            return

    if abs(me.x - marker.x) < 4 and abs(me.z - marker.z) < 4:
        cash += 500
        cash_sound.play()
        new_job()

    camera.position = lerp(camera.position, me.position - me.forward * 14 + Vec3(0, 8, 0),
                           min(dt * 5, 1))
    camera.look_at(me.position + Vec3(0, 2, 0))
    camera.rotation_z = 0
    away = int(distance((me.x, 0, me.z), (marker.x, 0, marker.z)))
    tip = 'E: get out' if driving else 'E: get in the pink car'
    hud.text = f'${cash}   Wanted {"*" * stars or "-"}\nDelivery (yellow beam): {away} m\n{tip}'

reset()
camera.position = Vec3(0, 8, -19)
app.run()