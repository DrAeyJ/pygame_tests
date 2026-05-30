import json
import time
import pygame
import music
import painter
from enemy import Enemy
from updater import update
from event_listing_handler import eventing

pygame.init()
screen = pygame.display.set_mode((1920, 1080))
pygame.display.set_caption("music")

with open('stats.json', 'w') as stats_f:
    json.dump({"x": 510, "y": 90, "events_list": [], "shake": 0, "combo_bar": 0, "combo_bar_mode": 0, "clock_time": 0, "attack_time": 999, "direction": "right"}, stats_f)
    stats_f.close()

running = True
update_clock = pygame.time.Clock()

hitbox_for_enemy = pygame.Rect(910, 540, 100, 100)
hitbox_for_enemy1 = pygame.Rect(650, 120, 100, 100)
king_opposite = Enemy(910, 540, "King0", hitbox_for_enemy, 100, 1, 50)
king_opposite1 = Enemy(650, 120, "King0", hitbox_for_enemy1, 100, 1, 50)

while running:
    screen.fill((0, 0, 0))

    with open('stats.json') as stats_f:
        s = json.load(stats_f)
        stats_f.close()

    for i in pygame.event.get():
        eventing(s['events_list'], i)

    painter.draw_all(screen)
    s = update()
    clock_tick = update_clock.tick() / 1000
    s['clock_time'] += clock_tick
    s['attack_time'] += clock_tick
    with open('stats.json', 'w') as stats_f:
        json.dump(s, stats_f)
        stats_f.close()

    #music.keep_up_the_music(clock_tick)

    pygame.display.flip()
    time.sleep(1 / 100)

pygame.quit()
