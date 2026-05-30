import json
import sys
import pygame
import random
import entities_on_board


def update():
    with open('stats.json') as stats_f:
        s = json.load(stats_f)
        stats_f.close()

    enemies_on_board = entities_on_board.get()
    for entity in enemies_on_board:
        entity.move()

    hitboxes_left_right = {'right': pygame.Rect(s['x'] + 50, s['y'], 100, 100), 'left': pygame.Rect(s['x'] - 50, s['y'], 100, 100)}

    if 'quit' in s['events_list']:
        sys.exit()
    if "key_pressed-119" in s['events_list'] and s['y'] - 5 in range(85, 895):  # w
        s['y'] -= 5
        if 'key_pressed-1073742049' in s['events_list']:  # shift + w
            s['y'] -= 5
    if "key_pressed-97" in s['events_list'] and s['x'] - 5 in range(505, 1315):  # a
        s['x'] -= 5
        if 'key_pressed-1073742049' in s['events_list']:  # shift + a
            s['x'] -= 5
    if "key_pressed-115" in s['events_list'] and s['y'] + 5 in range(85, 895):  # s
        s['y'] += 5
        if 'key_pressed-1073742049' in s['events_list']:  # shift + s
            s['y'] += 5
    if "key_pressed-100" in s['events_list'] and s['x'] + 5 in range(505, 1315):  # d
        s['x'] += 5
        if 'key_pressed-1073742049' in s['events_list']:  # shift + d
            s['x'] += 5
    if "key_pressed-32" in s['events_list']:  # space
        for enemy in entities_on_board.get():
            player_hitbox = hitboxes_left_right[s['direction']]
            if player_hitbox.colliderect(enemy.hitbox):
                enemy.take_dmg(random.randint(20, 33))
                enemy.shake += 10
                s['combo_bar'] += random.randint(20, 40)
                if s['clock_time'] < 1:
                    s['clock_time'] = 10
                if s['combo_bar'] >= 100:
                    if s['combo_bar_mode'] != 3:
                        s['combo_bar_mode'] += 1
                        s['combo_bar'] = 10
                        s['clock_time'] = 0
                    else:
                        s['combo_bar'] = 100
                        s['clock_time'] = 0
        s['events_list'].remove("key_pressed-32")

    for enemy in enemies_on_board:
        if enemy.shake > 0:
            enemy.shake -= 1

    if s['combo_bar'] > 0:
        if s['clock_time'] >= 1.5:
            s['combo_bar'] -= 0.5
            if s['combo_bar'] == 0 and s['combo_bar_mode'] != 0:
                s['combo_bar_mode'] -= 1
                s['combo_bar'] = 99

    entities_on_board.remove_dead()

    return s
