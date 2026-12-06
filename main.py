"""실행: python main.py   |   게임 규칙과 난이도는 game.py에 있다."""
import math
import pygame as pg
from game import Game, WIDTH, HEIGHT, FLOOR, SHELVES, TARGET_SCORE

INK = "#342e41"
CREAM = "#fff1d7"
WOOD = "#975a4b"
ORANGE = "#e38a48"


def box(s, color, x, y, w, h, radius=0):
    pg.draw.rect(s, color, (round(x), round(y), w, h), border_radius=radius)


def room():
    s = pg.Surface((WIDTH, HEIGHT))
    s.fill("#f3d8af")
    for x in range(0, WIDTH, 30):
        box(s, "#edd0a7", x, 0, 3, FLOOR)
    # 저녁 햇빛이 드는 창과 벽 액자
    box(s, WOOD, 90, 91, 222, 142, 7)
    box(s, "#a6cecd", 99, 100, 204, 123)
    pg.draw.circle(s, "#ffe6a4", (260, 133), 22)
    pg.draw.polygon(s, "#7ea9a0", [(99, 195), (159, 152), (222, 196), (265, 172), (302, 201), (302, 223), (99, 223)])
    box(s, CREAM, 194, 100, 7, 123)
    box(s, CREAM, 99, 161, 204, 6)
    box(s, WOOD, 79, 227, 245, 10, 4)
    box(s, WOOD, 429, 105, 68, 76, 3)
    box(s, CREAM, 435, 111, 56, 64)
    pg.draw.circle(s, "#deaa54", (462, 134), 12)
    pg.draw.polygon(s, "#829f94", [(438, 167), (457, 143), (471, 158), (480, 148), (489, 167)])
    for x in (73, 143):
        box(s, WOOD, x, 415, 10, 83)
    for x in (220, 505):
        box(s, WOOD, x, 340, 13, 158)
    for x in (596, 796):
        pg.draw.polygon(s, WOOD, [(x, 252), (x + 23, 252), (x, 279)])
    for left, right, top in SHELVES:
        box(s, WOOD, left, top, right - left, 13, 5)
        box(s, "#c8815b", left, top, right - left, 5, 2)
    box(s, "#ad7562", 0, FLOOR, WIDTH, HEIGHT - FLOOR)
    for x in range(30, WIDTH, 144):
        pg.draw.line(s, WOOD, (x, FLOOR + 4), (x - 34, HEIGHT), 2)
    box(s, "#714d46", 0, FLOOR, WIDTH, 4)
    return s


def cat(s, game, walking):
    # 작은 투명 그림을 그려 진행 방향에 따라 좌우 반전한다.
    sprite = pg.Surface((85, 58), pg.SRCALPHA)
    body = "#df8443"
    pg.draw.lines(sprite, body, False, [(22, 36), (13, 36), (8, 29), (8, 19)], 7)
    pg.draw.ellipse(sprite, body, (16, 25, 41, 23))
    pg.draw.polygon(sprite, body, [(39, 19), (40, 3), (51, 12), (59, 11), (68, 3), (69, 25)])
    box(sprite, body, 38, 13, 31, 25, 9)
    pg.draw.polygon(sprite, "#ffc6a3", [(42, 8), (43, 16), (48, 13)])
    pg.draw.circle(sprite, INK, (61, 22), 2)
    pg.draw.circle(sprite, "#794a43", (68, 26), 2)
    for x in (28, 35):
        pg.draw.line(sprite, "#ab5b37", (x, 26), (x + 1, 32), 3)
    stride = 3 if walking and pg.time.get_ticks() // 120 % 2 else 0
    box(sprite, body, 21 + stride, 41, 9, 10, 4)
    if game.paw_time > 0:
        box(sprite, body, 50, 32, 29, 8, 4)
        pg.draw.line(sprite, CREAM, (74, 27), (81, 23), 2)
    else:
        box(sprite, body, 46 - stride, 40, 9, 11, 4)
    if game.facing < 0:
        sprite = pg.transform.flip(sprite, True, False)
    s.blit(sprite, (round(game.x) - 42, round(game.y) - 51))


def draw_item(s, item):
    x, y = round(item.x), round(item.y)
    color = {"cup": "#608f95", "book": "#be565c", "pot": "#bd704b", "vase": "#677bad"}[item.kind]
    if item.landed and item.kind != "book":
        for offset, h in [(-10, 7), (1, 11), (10, 5)]:
            pg.draw.polygon(s, color, [(x+offset-4, y), (x+offset+4, y), (x+offset, y-h)])
    elif item.kind == "cup":
        pg.draw.circle(s, color, (x + 11, y - 13), 7, 3)
        box(s, color, x-11, y-21, 22, 21, 5)
        box(s, "#d8eeee", x-9, y-20, 18, 3, 2)
    elif item.kind == "book":
        box(s, color, x-17, y-11, 34, 11, 2)
        box(s, CREAM, x-14, y-8, 29, 4)
    elif item.kind == "pot":
        for dx, dy in [(-12, -39), (1, -49), (14, -37)]:
            pg.draw.ellipse(s, "#53786a", (x+dx-5, y+dy, 12, 21))
        pg.draw.polygon(s, color, [(x-14,y-22),(x+14,y-22),(x+9,y),(x-9,y)])
    else:
        pg.draw.ellipse(s, color, (x-14, y-30, 28, 30))
        box(s, color, x-6, y-38, 12, 17, 3)
        box(s, CREAM, x-10, y-18, 20, 3)


def main():
    pg.display.init()
    pg.font.init()
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    pg.display.set_caption("Cat Chaos | Afternoon Mischief")
    small, medium, large = [pg.font.Font(None, n) for n in (23, 32, 67)]
    background = room()
    clock = pg.time.Clock()
    game = Game()
    game.state = "ready"
    running = True
    while running:
        dt = min(clock.tick(60) / 1000, 0.05)
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    running = False
                elif event.key == pg.K_RETURN and game.state != "playing":
                    game = Game()
                elif event.key == pg.K_SPACE:
                    game.jump()
                elif event.key == pg.K_f:
                    game.swat()
        keys = pg.key.get_pressed()
        direction = int(keys[pg.K_RIGHT] or keys[pg.K_d]) - int(keys[pg.K_LEFT] or keys[pg.K_a])
        game.step(dt, direction)
        screen.blit(background, (0, 0))
        for item in game.items:
            draw_item(screen, item)
        cat(screen, game, direction and game.state == "playing" and game.grounded)
        box(screen, INK, 0, 0, WIDTH, 54)
        screen.blit(medium.render("CAT CHAOS", True, CREAM), (24, 16))
        screen.blit(small.render("LIVING ROOM", True, "#f4b484"), (170, 20))
        screen.blit(medium.render(f"{game.score} / {TARGET_SCORE} pts", True, CREAM), (625, 16))
        screen.blit(medium.render(f"{math.ceil(game.time_left):02}s", True, CREAM), (824, 16))
        screen.blit(small.render("A/D  MOVE      SPACE  JUMP      F  SWAT", True, CREAM), (24, 525))
        if game.state != "playing":
            title, line = {
                "ready": ("Afternoon Mischief", "Hop onto the furniture. Face an object and swat it off!"),
                "won": ("Perfect mischief!", f"You made {game.score} points before the clock ran out."),
                "lost": ("Nap time!", f"You made {game.score} of {TARGET_SCORE} points. Try the vase for 40!"),
            }[game.state]
            box(screen, INK, 176, 170, 548, 198, 17)
            for font, words, cy, color in [
                (large, title, 226, CREAM), (small, line, 279, CREAM),
                (small, "ENTER  /  PLAY", 329, "#f4b484")]:
                text = font.render(words, True, color)
                screen.blit(text, text.get_rect(center=(WIDTH // 2, cy)))
        pg.display.flip()
    pg.quit()


if __name__ == "__main__":
    main()
