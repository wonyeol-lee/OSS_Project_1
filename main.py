"""실행: python main.py   |   게임 규칙과 난이도는 game.py에 있다."""
from functools import lru_cache
from pathlib import Path
import pygame as pg
from game import Game, WIDTH, HEIGHT, WORLD_WIDTH, ROOMS, FLOOR, SHELVES, BASKETS, GOAL

GAME_TITLE = "Cat Chaos"
COATS = {
    "Orange Tabby": ("#df8443", "#ab5b37"),
    "Russian Blue": ("#778b9b", "#90bba2"),
    "Black Cat": ("#1c1c22", "#edc75a"),
    "White Cat": ("#fffefd", "#548599"),
    "Siamese": ("#e6d5b9", "#54403b"),
    "Silver Tabby": ("#aebbc6", "#677584"),
    "Tuxedo": ("#454352", "#fff3dc"),
    "Calico": ("#f4e3cb", "#d48c54"),
}
SAVE = Path.home() / ".cat_chaos_coat"


def load_coat():
    try:
        saved = SAVE.read_text(encoding="utf-8").strip()
    except (OSError, UnicodeError):
        saved = ""
    return saved if saved in COATS else "Orange Tabby"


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


def cat_sprite(coat, walking=False, swatting=False):
    # 작은 투명 그림을 그려 진행 방향에 따라 좌우 반전한다.
    sprite = pg.Surface((85, 58), pg.SRCALPHA)
    body, marking = COATS[coat]
    pg.draw.lines(sprite, body, False, [(22, 36), (13, 36), (8, 29), (8, 19)], 7)
    pg.draw.ellipse(sprite, body, (16, 25, 41, 23))
    pg.draw.polygon(sprite, body, [(39, 19), (40, 3), (51, 12), (59, 11), (68, 3), (69, 25)])
    box(sprite, body, 38, 13, 31, 25, 9)
    pg.draw.polygon(sprite, "#ffc6a3", [(42, 8), (43, 16), (48, 13)])
    eye = INK
    if coat == "Siamese":
        pg.draw.lines(sprite, marking, False, [(22, 36), (13, 36), (8, 29), (8, 19)], 7)
        pg.draw.polygon(sprite, marking, [(59, 12), (68, 3), (69, 17)])
        pg.draw.polygon(sprite, marking, [(39, 19), (40, 3), (51, 12)])
        pg.draw.ellipse(sprite, marking, (51, 16, 18, 18))
        eye = "#84c8df"
    elif coat in ("Russian Blue", "Black Cat", "White Cat"):
        eye = marking
    pg.draw.circle(sprite, eye, (61, 22), 2)
    pg.draw.circle(sprite, "#794a43", (68, 26), 2)
    if coat == "Calico":
        pg.draw.ellipse(sprite, marking, (20, 29, 15, 11))
        pg.draw.ellipse(sprite, INK, (38, 27, 10, 8))
    elif coat == "Tuxedo":
        pg.draw.ellipse(sprite, marking, (46, 28, 15, 9))
    elif coat in ("Orange Tabby", "Silver Tabby"):
        for x in (28, 35):
            pg.draw.line(sprite, marking, (x, 26), (x + 1, 32), 3)
    stride = 3 if walking and pg.time.get_ticks() // 120 % 2 else 0
    box(sprite, body, 21 + stride, 41, 9, 10, 4)
    if swatting:
        box(sprite, body, 50, 32, 29, 8, 4)
        pg.draw.line(sprite, CREAM, (74, 27), (81, 23), 2)
    else:
        box(sprite, body, 46 - stride, 40, 9, 11, 4)
    return sprite


def cat(s, game, walking, coat):
    sprite = cat_sprite(coat, walking, game.paw_time > 0)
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


@lru_cache(maxsize=6)
def keeper_sprite(pose, left):
    path = Path(__file__).resolve().parent / "assets" / f"keeper_{pose}.png"
    sprite = pg.image.load(str(path)).convert_alpha()
    if left and pose == "turn":
        sprite = pg.transform.flip(sprite, True, False)
    return sprite


def caretaker(screen, game):
    x = 670 - round(game.camera * 0.15)
    box(screen, "#916e68", x-63, 65, 126, 143, 12)
    box(screen, "#fff0d5", x-60, 68, 120, 137, 10)
    box(screen, "#c1d6cb", x-55, 73, 110, 129, 8)
    sprite = keeper_sprite(game.gaze, game.x-game.camera < x)
    screen.blit(sprite, sprite.get_rect(midbottom=(x, 202)))
    box(screen, WOOD, x-67, 202, 134, 7, 3)


def draw(screen, background, fonts, game, walking, coat):
    import math
    small, medium, large = fonts
    screen.blit(background, (0, 0), (game.camera, 0, WIDTH, HEIGHT))
    caretaker(screen, game)
    for item in game.items:
        draw_item(screen, item, game.camera)
    cat(screen, game, walking and game.state == "playing" and game.grounded, coat)
    status, tint = {
        "away": ("BACK TURNED", "#b7e1bc"),
        "turn": ("TURNING ...", "#ffd38b"),
        "watch": ("WATCHING", "#ffa7a3"),
    }[game.gaze]
    box(screen, INK, 0, 0, WIDTH, 54)
    label(screen, medium, GAME_TITLE, 94, 28)
    label(screen, small, ROOMS[int(game.x // WIDTH)], 242, 28)
    box(screen, tint, 329, 9, 178, 36, 12)
    label(screen, medium, status, 418, 28, INK)
    label(screen, medium, f"{game.broken} / 9 broken", 625, 28)
    secs = math.ceil(game.remaining)
    label(screen, medium, f"{secs//60:02}:{secs%60:02}", 833, 28)
    box(screen, INK, 15, 513, 420, 34, 10)
    label(screen, small, "A/D   Move       SPACE   Jump       F   Swat", 225, 530)
    prompt = {"away":"Move and swat!", "turn":"Land and stand still!", "watch":"Stay perfectly still!"}
    box(screen, INK, 629, 513, 255, 34, 10)
    label(screen, small, prompt[game.gaze], 756, 530, tint)
    if game.state == "playing":
        return
    title, line1, line2 = {
        "caught": ("Caught in the act!", "The keeper saw the cat move.", "During TURNING, release the keys and finish your jump."),
        "timeout": ("Time is up!", "The ten-minute round is over.", "Follow the shelves through all three rooms."),
        "won": ("Perfect mischief!", "Every breakable object hit the floor.", "You slipped past the keeper."),
    }[game.state]
    box(screen, INK, 103, 210, 694, 235, 18)
    label(screen, small, title, 450, 235, "#ffc38d")
    label(screen, large, GAME_TITLE, 450, 279)
    label(screen, small, line1, 450, 325)
    label(screen, small, line2, 450, 352)
    label(screen, medium, f"{game.score} pts     |     ENTER for main menu",450,410,CREAM)


def menu_buttons(page):
    if page == "home":
        return [(pg.Rect(305, 321, 290, 52), "Start Game"),
                (pg.Rect(305, 385, 290, 49), "Cat Shop")]
    cards = [(pg.Rect(114 + (i % 4) * 170, 185 + (i // 4) * 95, 156, 86), name)
             for i, name in enumerate(COATS)]
    return cards + [(pg.Rect(350, 382, 200, 44), "Back")]


def draw_menu(screen, background, fonts, page, coat, focus, notice):
    small, medium, large = fonts
    screen.blit(background, (0, 0))
    box(screen, INK, 80, 75, 740, 410, 24)
    label(screen, large, GAME_TITLE, 450, 133)
    if page == "home":
        sprite = pg.transform.scale2x(cat_sprite(coat))
        screen.blit(sprite, sprite.get_rect(center=(450, 210)))
        label(screen, small, "Break all 9 objects in 10 minutes. Freeze when watched.", 450, 281)
    else:
        label(screen, medium, "Cat Shop", 450, 162, "#ffc38d")
    for i, (rect, name) in enumerate(menu_buttons(page)):
        selected = name == coat
        color = "#c0dfc5" if selected or name == "Start Game" else CREAM
        pg.draw.rect(screen, color, rect, border_radius=12)
        if i == focus:
            pg.draw.rect(screen, "#ec9c60", rect.inflate(6, 6), 3, border_radius=14)
        if name in COATS:
            sprite = pg.transform.smoothscale(cat_sprite(name), (64, 44))
            screen.blit(sprite, sprite.get_rect(center=(rect.centerx, rect.y + 25)))
            label(screen, small, name, rect.centerx, rect.y + 55, INK)
            label(screen, small, "Equipped" if selected else "Equip", rect.centerx, rect.y + 75, INK)
        else:
            label(screen, medium, name, *rect.center, INK)
    label(screen, small, notice or "Click or use arrow keys and Enter", 450, 459)


def main():
    pg.display.init()
    pg.font.init()
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    pg.display.set_caption(GAME_TITLE)
    fonts = [pg.font.Font(None, n) for n in (23, 32, 67)]
    background = room()
    clock = pg.time.Clock()
    page = "home"
    focus = 0
    coat = load_coat()
    notice = ""
    game = None
    running = True
    while running:
        elapsed = clock.tick(60) / 1000
        if page == "round":
            game.advance_clock(elapsed)
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
                continue
            if page == "round":
                if event.type == pg.KEYDOWN:
                    if game.state != "playing" and event.key in (pg.K_RETURN, pg.K_ESCAPE):
                        page, focus = "home", 0
                    elif event.key == pg.K_ESCAPE:
                        page, focus = "home", 0
                    elif event.key == pg.K_SPACE:
                        game.jump()
                    elif event.key == pg.K_f:
                        game.swat()
                continue
            buttons = menu_buttons(page)
            choice = None
            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                choice = next((name for rect, name in buttons if rect.collidepoint(event.pos)), None)
            elif event.type == pg.KEYDOWN:
                if event.key in (pg.K_LEFT, pg.K_UP):
                    focus = (focus - 1) % len(buttons)
                elif event.key in (pg.K_RIGHT, pg.K_DOWN):
                    focus = (focus + 1) % len(buttons)
                elif event.key == pg.K_RETURN:
                    choice = buttons[focus][1]
                elif event.key == pg.K_ESCAPE:
                    if page == "home":
                        running = False
                    else:
                        choice = "Back"
            if choice == "Start Game":
                game = Game()
                page = "round"
            elif choice == "Cat Shop":
                page, focus, notice = "shop", list(COATS).index(coat), ""
            elif choice == "Back":
                page, focus, notice = "home", 1, ""
            elif choice in COATS:
                coat, focus = choice, list(COATS).index(choice)
                try:
                    SAVE.write_text(coat, encoding="utf-8")
                    notice = ""
                except OSError:
                    notice = "Equipped for this session only."
        if page == "round":
            keys = pg.key.get_pressed()
            direction = int(keys[pg.K_RIGHT] or keys[pg.K_d]) - int(keys[pg.K_LEFT] or keys[pg.K_a])
            dt = min(elapsed, 0.05)
            while dt > 0:
                step = min(dt, 1/120)
                game.step(step, direction)
                dt -= step
            draw(screen, background, fonts, game, direction, coat)
        else:
            draw_menu(screen, background, fonts, page, coat, focus, notice)
        pg.display.flip()
    pg.quit()


if __name__ == "__main__":
    main()
