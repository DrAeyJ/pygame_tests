import json
import os
import random
import sys
import pygame.draw
import entities_on_board


def draw_all(screen):
    draw_board(screen)
    draw_entities(screen)
    draw_interface(screen)
    draw_player(screen)


def set_sprite(sprite: pygame.sprite.Sprite, posx, posy, name=None):
    sprite: pygame.sprite.Sprite
    if name:
        sprite.image = load_image(f"{name}.png")
    sprite.rect = sprite.image.get_rect()
    sprite.rect.x = posx
    sprite.rect.y = posy
    return sprite


def load_image(nm):
    name = os.path.join('data', nm)
    if not os.path.isfile(name):
        print(f"\nLacking file '{name}' in game folder.")
        sys.exit()
    image = pygame.image.load(name)
    return image


def draw_interface(scr: pygame.Surface):
    with open('stats.json') as stats_f:
        s = json.load(stats_f)
        stats_f.close()

    bar_colours = ['green', 'yellow', 'red', 'purple']

    pygame.draw.rect(scr, pygame.Color(bar_colours[s['combo_bar_mode']]), (1710, 890 - 7 * s['combo_bar'], 100, 7 * s['combo_bar']))


def draw_board(scr):
    spr = pygame.sprite.Sprite(pygame.sprite.Group())
    spr.image = load_image(f"Tile.png")
    for j in range(15):
        for i in range(15):
            set_sprite(spr, 510 + 60 * i, 90 + 60 * j)
            spr.groups()[0].draw(scr)

    del spr


def draw_entities(scr):
    e = entities_on_board.get()

    for entity in e:
        shaking_sprite_x = random.randint(-entity.shake, entity.shake)
        shaking_sprite_y = random.randint(-entity.shake, entity.shake)

        entity.sprite.rect.x += shaking_sprite_x
        entity.sprite.rect.y += shaking_sprite_y
        entity.sprite.groups()[0].draw(scr)
        entity.sprite.rect.x -= shaking_sprite_x
        entity.sprite.rect.y -= shaking_sprite_y

        pygame.draw.rect(scr, pygame.Color((255, 0, 0)), pygame.Rect(entity.x, entity.y - 15, entity.hp, 15))

        pygame.draw.rect(scr, pygame.Color((255, 0, 0)), entity.hitbox, width=1)


def draw_player(scr):
    bar_colours = ['green', 'yellow', 'red', 'purple']

    with open('stats.json') as stats_f:
        s = json.load(stats_f)
        stats_f.close()

    spr = pygame.sprite.Sprite(pygame.sprite.Group())
    set_sprite(spr, s['x'], s['y'], name='King0')
    spr.groups()[0].draw(scr)

    pygame.draw.rect(scr, pygame.Color(bar_colours[s['combo_bar_mode']]), pygame.Rect(s['x'] + 50, s['y'], 100, 100), width=1)

    del spr
