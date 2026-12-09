"""고양이와 물건의 움직임. 좌표 (x, y)는 발 또는 물건 밑면의 중앙이다."""
from dataclasses import dataclass
import random

WIDTH, HEIGHT = 900, 560
FLOOR = 498
WORLD_WIDTH = WIDTH * 3
ROOMS = ("LIVING ROOM", "KITCHEN", "SUNROOM")
GRAVITY = 1050
JUMP_SPEED = 585
# 각 발판의 (왼쪽 끝, 오른쪽 끝, 윗면 높이). 작은 y가 더 높은 곳이다.
SHELVES = [
    (65, 205, 406), (276, 495, 310), (582, 775, 219),
    (943, 1115, 390), (1190, 1410, 303), (1500, 1685, 210),
    (1825, 1950, 347), (2100, 2265, 314), (2315, 2440, 386),
]
# 바구니는 옆에서 막히므로 뛰어넘거나 위에 올라선다.
BASKETS = [(702, 832, 399), (1370, 1510, 380), (1950, 2070, 411)]
GOAL = (2500, 2660, 274)
PLATFORMS = SHELVES + BASKETS + [GOAL]


@dataclass
class Item:
    kind: str
    x: float
    shelf: int
    points: int
    y: float = 0
    vx: float = 0
    vy: float = 0
    falling: bool = False
    landed: bool = False

    def __post_init__(self):
        self.y = SHELVES[self.shelf][2]


class Game:
    def __init__(self):
        self.x, self.y = 38.0, float(FLOOR)
        self.vy = 0.0
        self.facing = 1
        self.grounded = True
        self.paw_time = 0.0
        self.score = 0
        self.state = "playing"
        self.remaining = 600.0
        self.gaze = "away"
        self.phase_left = random.uniform(4.5, 8)
        self.items = [
            Item("cup", 175, 0, 10), Item("book", 326, 1, 15),
            Item("pot", 461, 1, 30), Item("vase", 731, 2, 40),
            Item("cup", 1060, 3, 10), Item("cup", 1250, 4, 10),
            Item("pot", 1370, 4, 30), Item("vase", 1643, 5, 40),
            Item("book", 1920, 6, 15), Item("pot", 2216, 7, 30),
            Item("cup", 2408, 8, 10),
        ]

    @property
    def camera(self):
        # 화면 앞쪽에 다음 발판이 보이도록 고양이를 왼쪽 40% 지점에 둔다.
        return max(0, min(WORLD_WIDTH - WIDTH, round(self.x - WIDTH * 0.4)))

    def jump(self):
        if self.state == "playing" and self.grounded:
            if self.gaze == "watch":
                self.state = "caught"
                return
            self.grounded = False
            self.vy = -JUMP_SPEED

    def swat(self):
        if self.state != "playing" or self.paw_time > 0:
            return
        if self.gaze == "watch":
            self.state = "caught"
            return
        self.paw_time = 0.18
        for item in self.items:
            ahead = (item.x - self.x) * self.facing
            if not item.landed and not item.falling and -6 <= ahead <= 61 and abs(item.y - self.y) < 32:
                item.vx = self.facing * 300

    def advance_clock(self, dt):
        if self.state != "playing":
            return
        self.remaining = max(0, self.remaining - dt)
        if self.remaining <= 0.000001:
            self.remaining = 0
            self.state = "timeout"
            return
        self.phase_left -= dt
        while self.phase_left <= 0:
            if self.gaze == "away":
                self.gaze = "turn"
                self.phase_left += 1.5
            elif self.gaze == "turn":
                self.gaze = "watch"
                self.phase_left += random.uniform(1.6, 3.6)
            else:
                self.gaze = "away"
                self.phase_left += random.uniform(4.5, 8)

    @property
    def broken(self):
        return sum(i.landed and i.kind != "book" for i in self.items)

    def step(self, dt, direction):
        if self.state != "playing":
            return
        self.paw_time = max(0, self.paw_time - dt)
        if direction:
            self.facing = direction
        next_x = max(24, min(WORLD_WIDTH - 24, self.x + direction * 235 * dt))
        for left, right, top in BASKETS:
            if self.y > top:
                if self.x <= left - 17 < next_x:
                    next_x = left - 17
                if next_x < right + 17 <= self.x:
                    next_x = right + 17
        if self.gaze == "watch" and (next_x != self.x or not self.grounded or self.paw_time > 0):
            self.state = "caught"
            return
        self.x = next_x
        old_y = self.y
        self.vy += GRAVITY * dt
        self.y += self.vy * dt
        self.grounded = False
        # 위로 점프할 때는 발판을 통과하고, 내려올 때 처음 만난 윗면에 착지한다.
        tops = [top for left, right, top in PLATFORMS if left - 17 <= self.x <= right + 17]
        for top in sorted(tops + [FLOOR]):
            if self.vy >= 0 and old_y <= top <= self.y:
                self.y, self.vy, self.grounded = top, 0, True
                break
        for item in self.items:
            if item.landed:
                continue
            item.x = max(14, min(WORLD_WIDTH - 14, item.x + item.vx * dt))
            if not item.falling:
                left, right, _ = SHELVES[item.shelf]
                item.falling = not left <= item.x <= right
                item.vx *= 0.55 ** dt
            if item.falling:
                item.vy += GRAVITY * dt
                item.y += item.vy * dt
                if item.y >= FLOOR:
                    item.y = FLOOR
                    item.landed = True
                    self.score += item.points
        if self.broken == sum(i.kind != "book" for i in self.items):
            self.state = "won"
