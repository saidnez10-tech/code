import math
import random
import sys
import io
import wave
import struct
import pygame

pygame.init()

# ---------------------------- ORIGINAL SOUND SYSTEM ----------------------------
# Original synthesized sounds inspired by the playful Roblox Monopoly style.
SOUND_ENABLED = True
SOUND_VOLUME = 0.55
SOUNDS = {}

try:
    pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)

    def make_tone(notes, duration=0.11, volume=0.35,
                  wave_type="sine", noise=0.0):
        rate = 22050
        samples = bytearray()
        total = max(1, int(rate * duration))

        for i in range(total):
            t = i / rate
            note_index = min(len(notes)-1, int(t / duration * len(notes)))
            freq = notes[note_index]
            phase = 2 * math.pi * freq * t

            envelope = (
                min(1.0, t / 0.012)
                * max(0.0, 1.0 - (t / duration) ** 1.7)
            )

            if wave_type == "square":
                value = 1.0 if math.sin(phase) >= 0 else -1.0
            elif wave_type == "triangle":
                value = (2 / math.pi) * math.asin(math.sin(phase))
            else:
                value = math.sin(phase)

            if noise:
                value = value * (1-noise) + random.uniform(-1, 1) * noise

            sample = int(max(-1, min(1, value * envelope * volume)) * 32767)
            samples.extend(struct.pack('<h', sample))

        buffer = io.BytesIO()

        with wave.open(buffer, 'wb') as wav:
            wav.setnchannels(1)
            wav.setsampwidth(2)
            wav.setframerate(rate)
            wav.writeframes(bytes(samples))

        buffer.seek(0)
        return pygame.mixer.Sound(file=buffer)

    SOUNDS = {
        "dice": make_tone([950, 520, 820, 410, 690], 0.20, 0.38, "triangle", 0.25),
        "buy": make_tone([660, 880, 1175], 0.25, 0.32),
        "cash": make_tone([880, 1175, 1568], 0.22, 0.30),
        "rent": make_tone([520, 390, 260], 0.24, 0.30, "triangle"),
        "tax": make_tone([430, 330], 0.20, 0.26),
        "land": make_tone([620, 780], 0.13, 0.24),
        "jail": make_tone([260, 190, 130], 0.42, 0.34, "square"),
        "go": make_tone([523, 659, 784, 1047], 0.42, 0.32),
        "click": make_tone([1050], 0.045, 0.20, "square"),
        "build": make_tone([440, 554, 659, 880], 0.28, 0.28),
        "win": make_tone([523, 659, 784, 1047, 784, 1047], 0.62, 0.34),
        "bankrupt": make_tone([392, 330, 262, 196], 0.48, 0.30, "triangle"),
    }

except pygame.error:
    SOUND_ENABLED = False


def play_sound(name):
    if SOUND_ENABLED and SOUNDS.get(name):
        try:
            SOUNDS[name].set_volume(SOUND_VOLUME)
            SOUNDS[name].play()
        except pygame.error:
            pass


# ---------------------------- CONFIGURATION ----------------------------

WIDTH, HEIGHT = 1180, 820
FPS = 60

SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Smart Monopoly - Python Edition")
CLOCK = pygame.time.Clock()

BG = (22, 31, 43)
PANEL = (31, 44, 59)
PANEL_LIGHT = (42, 58, 75)
CREAM = (245, 239, 218)
INK = (35, 43, 50)
GOLD = (239, 190, 75)
GREEN = (65, 164, 111)
RED = (218, 83, 78)
WHITE = (255, 255, 255)
MUTED = (173, 184, 194)

FONT = pygame.font.SysFont("arial", 17)
SMALL = pygame.font.SysFont("arial", 13)
MEDIUM = pygame.font.SysFont("arial", 22, bold=True)
BIG = pygame.font.SysFont("arial", 34, bold=True)
TITLE = pygame.font.SysFont("arial", 40, bold=True)

BOARD_X, BOARD_Y = 28, 72
CORNER = 88
TILE = 58
BOARD_SIZE = CORNER * 2 + TILE * 9
PANEL_X = BOARD_X + BOARD_SIZE + 28


# ---------------------------- BOARD DATA ----------------------------

RAW_SPACES = [
    ("GO", "go", 0, 0, None),
    ("Mediterranean Ave", "property", 60, 2, "brown"),
    ("Community Chest", "chest", 0, 0, None),
    ("Baltic Ave", "property", 60, 4, "brown"),
    ("Income Tax", "tax", 0, 200, None),
    ("Reading Railroad", "railroad", 200, 25, None),
    ("Oriental Ave", "property", 100, 6, "lightblue"),
    ("Chance", "chance", 0, 0, None),
    ("Vermont Ave", "property", 100, 6, "lightblue"),
    ("Connecticut Ave", "property", 120, 8, "lightblue"),
    ("Jail / Just Visiting", "jail", 0, 0, None),
    ("St. Charles Place", "property", 140, 10, "pink"),
    ("Electric Company", "utility", 150, 0, None),
    ("States Ave", "property", 140, 10, "pink"),
    ("Virginia Ave", "property", 160, 12, "pink"),
    ("Pennsylvania Railroad", "railroad", 200, 25, None),
    ("St. James Place", "property", 180, 14, "orange"),
    ("Community Chest", "chest", 0, 0, None),
    ("Tennessee Ave", "property", 180, 14, "orange"),
    ("New York Ave", "property", 200, 16, "orange"),
    ("Free Parking", "free", 0, 0, None),
    ("Kentucky Ave", "property", 220, 18, "red"),
    ("Chance", "chance", 0, 0, None),
    ("Indiana Ave", "property", 220, 18, "red"),
    ("Illinois Ave", "property", 240, 20, "red"),
    ("B&O Railroad", "railroad", 200, 25, None),
    ("Atlantic Ave", "property", 260, 22, "yellow"),
    ("Ventnor Ave", "property", 260, 22, "yellow"),
    ("Water Works", "utility", 150, 0, None),
    ("Marvin Gardens", "property", 280, 24, "yellow"),
    ("Go To Jail", "gotojail", 0, 0, None),
    ("Pacific Ave", "property", 300, 26, "green"),
    ("North Carolina Ave", "property", 300, 26, "green"),
    ("Community Chest", "chest", 0, 0, None),
    ("Pennsylvania Ave", "property", 320, 28, "green"),
    ("Short Line Railroad", "railroad", 200, 25, None),
    ("Chance", "chance", 0, 0, None),
    ("Park Place", "property", 350, 35, "darkblue"),
    ("Luxury Tax", "tax", 0, 100, None),
    ("Boardwalk", "property", 400, 50, "darkblue"),
]

GROUP_COLORS = {
    "brown": (145, 92, 58),
    "lightblue": (115, 194, 218),
    "pink": (207, 118, 164),
    "orange": (231, 139, 65),
    "red": (207, 73, 67),
    "yellow": (231, 197, 75),
    "green": (73, 151, 100),
    "darkblue": (75, 104, 177),
}


class Space:
    def __init__(self, data):
        self.name, self.kind, self.price, self.rent, self.group = data
        self.owner = None
        self.houses = 0


SPACES = [Space(x) for x in RAW_SPACES]


# ---------------------------- PLAYERS ----------------------------

PLAYER_COLORS = [
    (231, 83, 76),
    (62, 164, 220),
    (245, 190, 67),
    (91, 190, 128)
]

PLAYER_NAMES = ["YOU", "BOT 1", "BOT 2", "BOT 3"]


class Player:
    def __init__(self, name, color, is_human=False):
        self.name = name
        self.color = color
        self.is_human = is_human
        self.money = 1500
        self.position = 0
        self.properties = []
        self.jail_turns = 0
        self.bankrupt = False


players = [
    Player(PLAYER_NAMES[i], PLAYER_COLORS[i], i == 0)
    for i in range(4)
]

current = 0
rolled = False
last_roll = (1, 1)
message = "Welcome! Roll the dice to begin your turn."
message_timer = 0
winner = None


# ---------------------------- DRAWING HELPERS ----------------------------

def draw_text(surface, text, font, color, x, y, center=False):
    image = font.render(str(text), True, color)
    rect = image.get_rect()

    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)

    surface.blit(image, rect)
    return rect


def rounded_rect(surface, color, rect, radius=12, border=None, width=1):
    pygame.draw.rect(surface, color, rect, border_radius=radius)

    if border:
        pygame.draw.rect(surface, border, rect, width, border_radius=radius)


def button(surface, rect, label, enabled=True, color=GREEN):
    fill = color if enabled else (82, 91, 101)
    rounded_rect(surface, fill, rect, 10, (255, 255, 255, 35), 1)

    draw_text(
        surface,
        label,
        MEDIUM,
        WHITE if enabled else (190, 190, 190),
        rect.centerx,
        rect.centery,
        True
    )


def tile_rect(index):
    if index == 0:
        return pygame.Rect(
            BOARD_X + BOARD_SIZE - CORNER,
            BOARD_Y + BOARD_SIZE - CORNER,
            CORNER,
            CORNER
        )

    if 1 <= index <= 9:
        return pygame.Rect(
            BOARD_X + BOARD_SIZE - CORNER - index * TILE,
            BOARD_Y + BOARD_SIZE - CORNER,
            TILE,
            CORNER
        )

    if index == 10:
        return pygame.Rect(
            BOARD_X,
            BOARD_Y + BOARD_SIZE - CORNER,
            CORNER,
            CORNER
        )

    if 11 <= index <= 19:
        return pygame.Rect(
            BOARD_X,
            BOARD_Y + BOARD_SIZE - CORNER - (index - 10) * TILE,
            CORNER,
            TILE
        )

    if index == 20:
        return pygame.Rect(BOARD_X, BOARD_Y, CORNER, CORNER)

    if 21 <= index <= 29:
        return pygame.Rect(
            BOARD_X + CORNER + (index - 21) * TILE,
            BOARD_Y,
            TILE,
            CORNER
        )

    if index == 30:
        return pygame.Rect(
            BOARD_X + BOARD_SIZE - CORNER,
            BOARD_Y,
            CORNER,
            CORNER
        )

    return pygame.Rect(
        BOARD_X + BOARD_SIZE - CORNER,
        BOARD_Y + CORNER + (index - 31) * TILE,
        CORNER,
        TILE
    )


def wrapped_lines(text, max_chars):
    words = text.split()
    lines = []
    line = ""

    for word in words:
        if len(line) + len(word) + (1 if line else 0) <= max_chars:
            line = (line + " " + word).strip()
        else:
            if line:
                lines.append(line)
            line = word

    if line:
        lines.append(line)

    return lines


def draw_board():
    shadow = pygame.Rect(
        BOARD_X + 7,
        BOARD_Y + 8,
        BOARD_SIZE,
        BOARD_SIZE
    )

    rounded_rect(SCREEN, (10, 15, 22), shadow, 9)

    rounded_rect(
        SCREEN,
        CREAM,
        (BOARD_X, BOARD_Y, BOARD_SIZE, BOARD_SIZE),
        8,
        (194, 183, 157),
        3
    )

    for i, space in enumerate(SPACES):
        rect = tile_rect(i)

        pygame.draw.rect(SCREEN, (252, 248, 232), rect)
        pygame.draw.rect(SCREEN, (175, 168, 149), rect, 1)

        if space.group:
            strip = GROUP_COLORS[space.group]

            if i in range(1, 10):
                pygame.draw.rect(
                    SCREEN, strip,
                    (rect.x, rect.y, rect.w, 12)
                )
            elif i in range(11, 20):
                pygame.draw.rect(
                    SCREEN, strip,
                    (rect.right - 12, rect.y, 12, rect.h)
                )
            elif i in range(21, 30):
                pygame.draw.rect(
                    SCREEN, strip,
                    (rect.x, rect.bottom - 12, rect.w, 12)
                )
            else:
                pygame.draw.rect(
                    SCREEN, strip,
                    (rect.x, rect.y, 12, rect.h)
                )

        if rect.w > rect.h:
            label_y = rect.y + (18 if i >= 21 else 25)
            lines = wrapped_lines(space.name, 10)

            for j, line in enumerate(lines[:3]):
                draw_text(
                    SCREEN, line, SMALL, INK,
                    rect.centerx, label_y + j * 13, True
                )

            if space.price:
                draw_text(
                    SCREEN, f"${space.price}", SMALL,
                    (70, 76, 78),
                    rect.centerx, rect.bottom - 15, True
                )

        elif rect.h > rect.w:
            lines = wrapped_lines(space.name, 10)
            start_y = rect.centery - (len(lines) * 7)

            for j, line in enumerate(lines[:3]):
                draw_text(
                    SCREEN, line, SMALL, INK,
                    rect.centerx, start_y + j * 13, True
                )

            if space.price:
                draw_text(
                    SCREEN, f"${space.price}", SMALL,
                    (70, 76, 78),
                    rect.centerx, rect.bottom - 12, True
                )

        else:
            draw_text(
                SCREEN, space.name, SMALL, INK,
                rect.centerx, rect.centery - 9, True
            )

        if space.owner is not None:
            pygame.draw.circle(
                SCREEN,
                players[space.owner].color,
                (rect.centerx, rect.centery + 13),
                5
            )

            pygame.draw.circle(
                SCREEN,
                WHITE,
                (rect.centerx, rect.centery + 13),
                5,
                1
            )

            if space.houses:
                marker = "H" if space.houses == 5 else str(space.houses)

                pygame.draw.circle(
                    SCREEN,
                    GREEN,
                    (rect.centerx + 13, rect.centery + 13),
                    8
                )

                draw_text(
                    SCREEN, marker, SMALL, WHITE,
                    rect.centerx + 13, rect.centery + 7, True
                )

    center_rect = pygame.Rect(
        BOARD_X + CORNER + 10,
        BOARD_Y + CORNER + 10,
        BOARD_SIZE - 2 * CORNER - 20,
        BOARD_SIZE - 2 * CORNER - 20
    )

    rounded_rect(SCREEN, (229, 222, 198), center_rect, 12)

    draw_text(
        SCREEN, "MONOPOLY", TITLE,
        (48, 75, 73),
        center_rect.centerx, center_rect.y + 55, True
    )

    draw_text(
        SCREEN, "PYTHON EDITION", SMALL,
        (101, 112, 101),
        center_rect.centerx, center_rect.y + 88, True
    )

    pygame.draw.line(
        SCREEN,
        (188, 178, 151),
        (center_rect.x + 45, center_rect.y + 112),
        (center_rect.right - 45, center_rect.y + 112),
        2
    )

    draw_text(
        SCREEN,
        "BUY • RENT • BUILD YOUR EMPIRE",
        SMALL,
        (88, 96, 88),
        center_rect.centerx,
        center_rect.y + 140,
        True
    )

    draw_die(center_rect.centerx - 47, center_rect.centery + 20, last_roll[0])
    draw_die(center_rect.centerx + 12, center_rect.centery + 20, last_roll[1])

    for p_index, player in enumerate(players):
        if player.bankrupt:
            continue

        rect = tile_rect(player.position)

        same = [
            p for p in players[:p_index]
            if not p.bankrupt and p.position == player.position
        ]

        offset = len(same)
        angle = offset * 1.45
        radius = 13

        cx = rect.centerx + int(math.cos(angle) * radius)
        cy = rect.centery + int(math.sin(angle) * radius)

        pygame.draw.circle(
            SCREEN, (35, 40, 45),
            (cx + 2, cy + 3), 10
        )

        pygame.draw.circle(
            SCREEN, player.color, (cx, cy), 10
        )

        pygame.draw.circle(
            SCREEN, WHITE, (cx, cy), 10, 2
        )


def draw_die(x, y, value):
    rect = pygame.Rect(x, y, 42, 42)
    rounded_rect(SCREEN, WHITE, rect, 8, (190, 190, 190), 2)

    positions = {
        1: [(0, 0)],
        2: [(-1, -1), (1, 1)],
        3: [(-1, -1), (0, 0), (1, 1)],
        4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
        5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)],
        6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]
    }

    for dx, dy in positions.get(value, positions[1]):
        pygame.draw.circle(
            SCREEN,
            (40, 45, 50),
            (x + 21 + dx * 11, y + 21 + dy * 11),
            3
        )


def set_message(text):
    global message, message_timer
    message = text
    message_timer = pygame.time.get_ticks() + 6500


def active_players():
    return [p for p in players if not p.bankrupt]


def next_player():
    global current, rolled

    if len(active_players()) <= 1:
        return

    for _ in range(len(players)):
        current = (current + 1) % len(players)

        if not players[current].bankrupt:
            break

    rolled = False
    set_message(f"{players[current].name}'s turn. Roll the dice!")
    run_bot_turns()


def calculate_rent(space, dice_total):
    if space.kind == "railroad":
        count = sum(
            1 for s in SPACES
            if s.kind == "railroad" and s.owner == space.owner
        )
        return 25 * (2 ** max(0, count - 1))

    if space.kind == "utility":
        count = sum(
            1 for s in SPACES
            if s.kind == "utility" and s.owner == space.owner
        )
        return dice_total * (10 if count >= 2 else 4)

    if space.houses:
        multipliers = [1, 5, 15, 45, 80, 125]
        return space.rent * multipliers[min(space.houses, 5)]

    owned_group = [
        s for s in SPACES if s.group == space.group
    ]

    owns_all = (
        bool(owned_group)
        and all(s.owner == space.owner for s in owned_group)
    )

    return space.rent * (2 if owns_all else 1)


def group_indices(group):
    return [
        i for i, s in enumerate(SPACES)
        if s.group == group
    ]


def bot_should_buy(player, index):
    space = SPACES[index]

    if space.owner is not None or player.money < space.price:
        return False

    player_id = players.index(player)
    cash_after = player.money - space.price
    reserve = 180 + 45 * len(player.properties)

    if space.kind == "railroad":
        owned = sum(
            1 for s in SPACES
            if s.kind == "railroad" and s.owner == player_id
        )

        return cash_after >= reserve and (
            owned > 0 or player.money >= 700
        )

    if space.kind == "utility":
        owned = sum(
            1 for s in SPACES
            if s.kind == "utility" and s.owner == player_id
        )

        return cash_after >= reserve and (
            owned > 0 or player.money >= 800
        )

    ids = group_indices(space.group)

    mine = sum(
        1 for i in ids
        if SPACES[i].owner == player_id
    )

    opponents = sum(
        1 for i in ids
        if SPACES[i].owner not in (None, player_id)
    )

    completes_set = mine == len(ids) - 1

    if completes_set:
        return cash_after >= 150

    if cash_after < reserve:
        return False

    strategic_value = space.rent * 7 + (90 if mine > 0 else 0)

    if opponents:
        strategic_value += 35

    return strategic_value >= space.price * 0.48 and (
        player.money >= 650 or space.price <= 160
    )


def bot_build(player):
    player_id = players.index(player)

    if player.money < 450:
        return

    choices = []

    for group in {s.group for s in SPACES if s.group}:
        ids = group_indices(group)

        if not ids or not all(
            SPACES[i].owner == player_id for i in ids
        ):
            continue

        levels = [SPACES[i].houses for i in ids]
        lowest = min(levels)

        for i in ids:
            space = SPACES[i]

            if space.houses >= 5 or space.houses > lowest:
                continue

            build_cost = (
                50 if group in ("brown", "lightblue")
                else 100 if group in ("pink", "orange")
                else 150 if group in ("red", "yellow")
                else 200
            )

            if player.money - build_cost < 350:
                continue

            traffic = (
                1.35 if group in ("orange", "red", "yellow")
                else 1.0
            )

            score = (
                space.rent * (1 + space.houses * 1.8) * traffic
            ) / max(1, build_cost)

            choices.append((score, i))

    if choices:
        _, index = max(choices)
        space = SPACES[index]
        space.houses += 1

        build_cost = (
            50 if space.group in ("brown", "lightblue")
            else 100 if space.group in ("pink", "orange")
            else 150 if space.group in ("red", "yellow")
            else 200
        )

        player.money -= build_cost

        set_message(
            f"{player.name} developed {space.name} "
            f"(level {space.houses})."
        )

        play_sound("build")


def human_build():
    player = players[current]
    player_id = players.index(player)
    choices = []

    for group in {s.group for s in SPACES if s.group}:
        ids = group_indices(group)

        if ids and all(
            SPACES[i].owner == player_id for i in ids
        ):
            lowest = min(SPACES[i].houses for i in ids)

            for i in ids:
                space = SPACES[i]

                cost = (
                    50 if space.group in ("brown", "lightblue")
                    else 100 if space.group in ("pink", "orange")
                    else 150 if space.group in ("red", "yellow")
                    else 200
                )

                if (
                    space.houses < 5
                    and space.houses == lowest
                    and player.money >= cost
                ):
                    choices.append(
                        (space.rent * (1 + space.houses), i, cost)
                    )

    if not choices:
        set_message(
            "You need a complete color group and enough cash to build."
        )
        return

    _, index, cost = max(choices)
    SPACES[index].houses += 1
    player.money -= cost

    set_message(
        f"You developed {SPACES[index].name} "
        f"(level {SPACES[index].houses})."
    )

    play_sound("build")


def pay(player, amount, recipient=None):
    amount = max(0, int(amount))
    paid = min(player.money, amount)
    player.money -= paid

    if recipient is not None:
        players[recipient].money += paid

    if player.money < amount:
        player.bankrupt = True

        for s in SPACES:
            if s.owner == players.index(player):
                s.owner = None
                s.houses = 0

        player.properties.clear()

        set_message(
            f"{player.name} went bankrupt! "
            "Their properties are now unowned."
        )

        play_sound("bankrupt")

    return paid