# main.py
import pygame
import math
import random
from data import CONSTELLATIONS
from recognizer import recognize
from background import Sky
from effects import burst

pygame.init()
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Угадай созвездие")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 28)
big_font = pygame.font.SysFont("arial", 40, bold=True)
small_font = pygame.font.SysFont("arial", 22)

PASS_PERCENT = 60          
sky = Sky(WIDTH, HEIGHT)

stars = []                 
particles = []             

mode = "name"              
target = random.choice(list(CONSTELLATIONS))   
score = 0
message = "Enter - проверить"
fact_text = ""             
solved = False             


def to_percent(dist):
    return max(0, int(100 - dist * 150))


def find_star(pos, radius=15):
    for i, s in enumerate(stars):
        if math.dist(pos, s) < radius:
            return i
    return None


def wrap_text(text, fnt, max_width):
    words = text.split()
    result = []
    current = ""
    for word in words:
        test = (current + " " + word).strip()
        if fnt.size(test)[0] <= max_width:     
            current = test
        else:
            result.append(current)
            current = word
    if current:
        result.append(current)
    return result


def new_round():
    global target, message, fact_text, solved, selected
    stars.clear()
    selected = None
    fact_text = ""
    solved = False
    message = "Enter - проверить"
    target = random.choice(list(CONSTELLATIONS))


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                stars.append(event.pos)

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN and len(stars) >= 3 and not solved:
                result = recognize(stars, CONSTELLATIONS)

                if mode == "name":
                    matched = target                          
                    percent = to_percent(dict(result)[target])
                else:
                    matched, best_dist = result[0]            
                    percent = to_percent(best_dist)

                if percent >= PASS_PERCENT:
                    solved = True
                    message = f"Верно! {matched}: {percent}%"
                    facts_list = CONSTELLATIONS[matched].get("facts", [])
                    if isinstance(facts_list, list) and facts_list:
                        fact_text = random.choice(facts_list)
                    elif isinstance(facts_list, str):
                        fact_text = facts_list
                    else:
                        fact_text = ""
    
                    if mode == "name":
                        score += percent
                    for _ in range(3):                        
                        burst(particles, random.randint(200, WIDTH - 200),
                              random.randint(100, HEIGHT // 2))
                else:
                    if mode == "name":
                        message = f"Не похоже на {target} ({percent}%). Попробуй ещё"
                    else:
                        message = f"Не уверен... ближе всего {matched} ({percent}%)"

            elif event.key == pygame.K_n:                     
                new_round()
            elif event.key == pygame.K_c:                     
                stars.clear()
                selected = None
            elif event.key == pygame.K_m:                     
                mode = "free" if mode == "name" else "name"
                new_round()

    
    sky.draw(screen, pygame.time.get_ticks() / 1000)

    for s in stars:
        r=random.randint(5,7)
        pygame.draw.circle(screen, (255, 255, 0), s, r)

    
    for p in particles:
        p.update()
        p.draw(screen)
    particles = [p for p in particles if p.life > 0]

    
    if mode == "name":
        title = f"Нарисуй: {target}"
    else:
        title = "Свободное рисование"
    screen.blit(big_font.render(title, True, (255, 240, 200)), (20, 15))
    screen.blit(font.render(message, True, (230, 230, 255)), (20, 70))
    if mode == "name":
        screen.blit(font.render(f"Очки: {score}", True, (255, 220, 120)), (WIDTH - 180, 20))

   
    hint = "ЛКМ - звезда | Enter - проверить | N - новое | C - очистить | M - режим"
    screen.blit(small_font.render(hint, True, (160, 170, 210)), (20, HEIGHT - 30))

    if fact_text:
        fact_lines = wrap_text(fact_text, small_font, WIDTH - 80)
        panel_h = 20 + len(fact_lines) * 28
        panel = pygame.Surface((WIDTH - 40, panel_h), pygame.SRCALPHA)
        panel.fill((10, 10, 40, 180))                         # 4-е число - прозрачность
        screen.blit(panel, (20, HEIGHT - 50 - panel_h))
        for k, line_text in enumerate(fact_lines):
            screen.blit(small_font.render(line_text, True, (255, 255, 255)),
                        (40, HEIGHT - 40 - panel_h + k * 28))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
