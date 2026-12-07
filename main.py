"""실행: python main.py   |   게임 규칙과 난이도는 game.py에 있다."""
import pygame as pg
from game import Game, WIDTH, HEIGHT, WORLD_WIDTH, ROOMS, FLOOR, SHELVES, BASKETS, GOAL

INK = "#352f42"
CREAM = "#fff3dc"
WOOD = "#965946"


def box(s, color, x, y, w, h, radius=0):
    pg.draw.rect(s, color, (round(x), round(y), w, h), border_radius=radius)


def window(s, x, y, w, h):
    box(s, "#c99674", x-6, y-6, w+12, h+12, 8)
    box(s, CREAM, x, y, w, h, 5)
    glass = s.subsurface((x+8, y+8, w-16, h-16))
    glass.fill("#a1ced4")
    pg.draw.circle(glass, "#ffeaaf", (w*2//3, h//3), 24)
    for i in range(5):
        pg.draw.circle(glass, "#83b2a4", (i*72, h-17), 46+i%3*12)
        pg.draw.circle(glass, "#65918a", (i*71-30, h+9), 44+i%2*15)
    box(s, CREAM, x+w//2-4, y, 8, h)
    box(s, CREAM, x, y+h//2, w, 6)
    box(s, WOOD, x-15, y+h, w+30, 10, 4)


def plant(s, x, y):
    for dx, dy in [(-35, -70), (32, -87), (2, -105), (-25, -118), (24, -56)]:
        pg.draw.line(s, "#477666", (x, y-25), (x+dx, y+dy), 4)
        pg.draw.ellipse(s, "#628f78" if dx < 0 else "#477666", (x+dx-12, y+dy-17, 25, 42))
    pg.draw.polygon(s, "#bf7053", [(x-24,y-44),(x+24,y-44),(x+18,y),(x-18,y)])
    box(s, "#e09167", x-28, y-48, 56, 12, 4)


def room():
    # 게임 화면의 세 배 크기로 배경을 한 번만 그리고, 필요한 사각형만 화면에 복사한다.
    s = pg.Surface((WORLD_WIDTH, HEIGHT))
    s.fill("#f5dfbb")
    for x in range(0, WIDTH, 32):
        box(s, "#f0d5ad", x, 0, 4, FLOOR)
    box(s, "#d7e7db", WIDTH, 0, WIDTH, FLOOR)
    for y in range(100, FLOOR, 38):
        for x in range(WIDTH, WIDTH*2, 75):
            box(s, "#c7dcd1", x, y, 74, 36, 4)
    box(s, "#f5d2bc", WIDTH*2, 0, WIDTH, FLOOR)
    for x in (WIDTH, WIDTH*2):
        box(s, "#af755d", x-9, 0, 18, FLOOR)
        box(s, "#d69c71", x-6, 0, 7, FLOOR)
    box(s, "#ca946f", 0, FLOOR-21, WORLD_WIDTH, 21)
    box(s, "#eab589", 0, FLOOR-22, WORLD_WIDTH, 5)
    window(s, 78, 113, 231, 155)
    window(s, 991, 136, 220, 137)
    window(s, 1877, 102, 285, 169)
    window(s, 2426, 89, 234, 168)
    # 소파와 쿠션, 액자
    box(s, "#82998a", 251, 359, 346, 123, 34)
    for x in (277, 427):
        box(s, "#a1b6a0", x, 370, 143, 75, 17)
    box(s, "#e8b35e", 305, 388, 61, 51, 10)
    box(s, "#f6dcc0", 493, 382, 53, 55, 11)
    box(s, "#6c897e", 246, 428, 355, 55, 18)
    for x in (258, 568):
        box(s, WOOD, x, 481, 17, 17)
    for x in (405, 492):
        box(s, WOOD, x, 112, 69, 84, 4)
        box(s, CREAM, x+5, 117, 59, 74)
        pg.draw.circle(s, "#efaa63", (x+35, 144), 14)
        pg.draw.polygon(s, "#7ea295", [(x+9,181),(x+24,157),(x+39,171),(x+51,160),(x+60,181)])
    for x in (1222, 1398, 1574):
        box(s, "#60847e", x, 414, 171, 84, 5)
        box(s, "#7c9f94", x+6, 420, 159, 72, 4)
        box(s, "#f6d295", x+68, 433, 35, 5, 2)
    box(s, "#fff1d4", 1216, 402, 536, 13, 5)
    for x in (1305, 1735):
        box(s, WOOD, x-2, 54, 4, 52)
        pg.draw.circle(s, CREAM, (x, 128), 13)
        pg.draw.polygon(s, "#ce7752", [(x-10,101),(x+10,101),(x+29,127),(x-29,127)])
    for x in (643, 1772, 2170, 2250, 2610):
        plant(s, x, FLOOR)
    for left, right, top in SHELVES:
        if top > 350:
            for x in (left+12, right-23):
                box(s, WOOD, x, top+8, 11, FLOOR-top-8)
        else:
            for x in (left+18, right-39):
                pg.draw.polygon(s, WOOD, [(x,top+10),(x+23,top+10),(x,top+33)])
        box(s, WOOD, left, top, right-left, 15, 5)
        box(s, "#cf845b", left, top, right-left, 6, 3)
    for left, right, top in BASKETS:
        box(s, "#af7444", left, top, right-left, FLOOR-top, 10)
        for y in range(top+18, FLOOR-5, 13):
            box(s, "#dc9e5f", left+3, y, right-left-6, 8, 4)
        for x in range(left+11, right-3, 24):
            box(s, "#bf834a", x, top+10, 5, FLOOR-top-13, 2)
        box(s, "#784d37", left-4, top, right-left+8, 11, 5)
        box(s, "#ffcc83", left-4, top, right-left+8, 5, 2)
        cx = (left+right)//2
        pg.draw.lines(s, CREAM, False, [(cx-13,top+40),(cx,top+28),(cx+13,top+40)], 5)
    left, right, top = GOAL
    box(s, WOOD, left-7, top+21, right-left+14, 15, 6)
    box(s, "#b64357", left, top, right-left, 27, 13)
    box(s, "#ea6972", left, top, right-left, 18, 9)
    for x in range(left+16, right-4, 21):
        pg.draw.circle(s, "#ffd3ae", (x,top+9), 3)
    box(s, "#ad7562", 0, FLOOR, WORLD_WIDTH, HEIGHT-FLOOR)
    for x in range(30, WORLD_WIDTH, 144):
        pg.draw.line(s, WOOD, (x, FLOOR+4), (x-34, HEIGHT), 2)
    box(s, "#714d46", 0, FLOOR, WORLD_WIDTH, 4)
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
    s.blit(sprite, (round(game.x) - game.camera - 42, round(game.y) - 51))


def draw_item(s, item, camera):
    x, y = round(item.x) - camera, round(item.y)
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


def label(screen, font, words, x, y, color=CREAM):
    text = font.render(words, True, color)
    screen.blit(text, text.get_rect(center=(x, y)))


def draw(screen, background, fonts, game, walking):
    small, medium, large = fonts
    screen.blit(background, (0, 0), (game.camera, 0, WIDTH, HEIGHT))
    for item in game.items:
        draw_item(screen, item, game.camera)
    gx = (GOAL[0]+GOAL[1])//2 - game.camera
    if game.state == "won":
        # 도착한 고양이는 쿠션 가운데에서 동그랗게 몸을 만다.
        y = GOAL[2]
        pg.draw.ellipse(screen, "#df8443", (gx-36, y-32, 64, 32))
        box(screen, "#e8934d", gx+4, y-26, 33, 26, 10)
        for x in (gx+5, gx+25):
            pg.draw.polygon(screen, "#e8934d", [(x,y-21),(x+2,y-32),(x+11,y-21)])
            pg.draw.line(screen, INK, (x+2,y-12), (x+7,y-12), 2)
        box(screen, "#bf6038", gx-31, y-10, 40, 10, 5)
        label(screen, small, "Z", gx+40, y-44, INK)
        label(screen, medium, "Z", gx+54, y-64, INK)
    else:
        box(screen, INK, gx-44, 126, 88, 32, 15)
        label(screen, small, "GOAL", gx, 143)
        pg.draw.polygon(screen, INK, [(gx-9,156),(gx+9,156),(gx,166)])
        cat(screen, game, walking and game.state == "playing" and game.grounded)

    box(screen, INK, 0, 0, WIDTH, 54)
    label(screen, medium, "CAT CHAOS", 95, 28)
    label(screen, small, ROOMS[int(game.x // WIDTH)], 252, 28, "#ffc38d")
    progress = min(1, max(0, (game.x-38)/(GOAL[0]-38)))
    box(screen, "#66576b", 360, 24, 310, 7, 3)
    box(screen, "#fbb575", 360, 24, round(310*progress), 7, 3)
    pg.draw.circle(screen, CREAM, (360+round(310*progress), 27), 6)
    label(screen, medium, f"{game.score} pts", 808, 28)
    box(screen, INK, 17, 511, 379, 36, 12)
    label(screen, small, "A/D   Move      SPACE   Jump      F   Swat", 207, 530)
    box(screen, INK, 653, 511, 230, 36, 12)
    label(screen, small, "Find the red cushion  >>" if game.state != "won" else "Home sweet home", 768, 530)
    if game.state == "ready":
        box(screen, INK, 171, 147, 558, 231, 20)
        label(screen, small, "CAT CHAOS", 450, 182, "#ffc38d")
        label(screen, large, "The Sunny Spot", 450, 232)
        label(screen, small, "Jump over baskets and reach the red cushion on the right.", 450, 277)
        label(screen, small, "Swat objects off shelves for bonus points.", 450, 302)
        label(screen, small, "ENTER   /   START", 450, 347, "#ffc38d")
    elif game.state == "won":
        box(screen, INK, 63, 158, 482, 215, 18)
        label(screen, small, "STAGE CLEAR", 304, 194, "#ffc38d")
        label(screen, large, "Nap time!", 304, 244)
        count = sum(i.landed for i in game.items)
        label(screen, medium, f"{count} / {len(game.items)} objects     {game.score} pts", 304, 292)
        label(screen, small, "ENTER   /   PLAY AGAIN", 304, 341, "#ffc38d")


def main():
    pg.display.init()
    pg.font.init()
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    pg.display.set_caption("Cat Chaos | The Sunny Spot")
    fonts = [pg.font.Font(None, n) for n in (23, 32, 67)]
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
        # 느린 컴퓨터에서도 점프 높이와 착지 판정을 일정하게 유지한다.
        while dt > 0:
            step = min(dt, 1/120)
            game.step(step, direction)
            dt -= step
        draw(screen, background, fonts, game, direction)
        pg.display.flip()
    pg.quit()


if __name__ == "__main__":
    main()
