"""고양이와 물건의 움직임. 좌표 (x, y)는 발 또는 물건 밑면의 중앙이다."""
from dataclasses import dataclass

WIDTH, HEIGHT = 900, 560
FLOOR = 498
ROUND_SECONDS = 60
TARGET_SCORE = 80
GRAVITY = 1050
JUMP_SPEED = 585
# 각 발판의 (왼쪽 끝, 오른쪽 끝, 윗면 높이). 작은 y가 더 높은 곳이다.
SHELVES = [(55, 170, 410), (201, 535, 335), (565, 837, 242)]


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
        self.time_left = float(ROUND_SECONDS)
        self.state = "playing"
        self.items = [Item("cup", 140, 0, 10), Item("book", 245, 1, 15),
                      Item("pot", 480, 1, 30), Item("cup", 600, 2, 10),
                      Item("vase", 793, 2, 40)]

    def jump(self):
        if self.state == "playing" and self.grounded:
            self.grounded = False
            self.vy = -JUMP_SPEED

    def swat(self):
        if self.state != "playing" or self.paw_time > 0:
            return
        self.paw_time = 0.18
        for item in self.items:
            ahead = (item.x - self.x) * self.facing
            if not item.landed and not item.falling and -6 <= ahead <= 61 and abs(item.y - self.y) < 32:
                item.vx = self.facing * 300

    def step(self, dt, direction):
        if self.state != "playing":
            return
        self.paw_time = max(0, self.paw_time - dt)
        if direction:
            self.facing = direction
        self.x = max(18, min(WIDTH - 18, self.x + direction * 235 * dt))
        old_y = self.y
        self.vy += GRAVITY * dt
        self.y += self.vy * dt
        self.grounded = False
        # 위로 점프할 때는 발판을 통과하고, 내려올 때 처음 만난 윗면에 착지한다.
        tops = [top for left, right, top in SHELVES if left - 6 <= self.x <= right + 6]
        for top in sorted(tops + [FLOOR]):
            if self.vy >= 0 and old_y <= top <= self.y:
                self.y, self.vy, self.grounded = top, 0, True
                break
        for item in self.items:
            if item.landed:
                continue
            item.x = max(14, min(WIDTH - 14, item.x + item.vx * dt))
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
        self.time_left = max(0, self.time_left - dt)
        if self.score >= TARGET_SCORE:
            self.state = "won"
        elif self.time_left == 0:
            self.state = "lost"
