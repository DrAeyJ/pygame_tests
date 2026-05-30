import json
import random
import pygame
import entities_on_board
import painter


class Enemy:
    def __init__(self, x, y, name, hitbox, hp, attack, parry_chance):
        self.x = x
        self.y = y
        self.name = name
        self.shake = 0
        self.sprite = painter.set_sprite(pygame.sprite.Sprite(pygame.sprite.Group()), self.x, self.y, name=self.name)
        self.hitbox = hitbox
        self.hp = hp
        self.attack = attack
        self.parry_chance = parry_chance
        self.clock = pygame.time.Clock()
        self.enemy_time = 0
        self.speed = 2
        self.moving_to = [0, 0]
        self.alive = True

        h_list = entities_on_board.get()
        h_list.append(self)
        entities_on_board.update(h_list)

    def idle_sprite(self):
        pass

    def move(self):
        s = json.load(open('stats.json'))
        if self.enemy_time <= 1:
            dx = self.moving_to[0] - self.x
            dy = self.moving_to[1] - self.y
            d = (dx ** 2 + dy ** 2) ** 0.5

            try:
                dx /= (d / (self.speed ** 2))
                dy /= (d / (self.speed ** 2))
            except ZeroDivisionError:
                dx, dy = 0, 0
            if self.x + dx // 1 in range(510, 1410):
                self.x += dx // 1
                self.hitbox.move_ip(dx // 1, 0)
                self.sprite.rect.x += dx // 1
            if self.y + dy // 1 in range(90, 990):
                self.y += dy // 1
                self.hitbox.move_ip(0, dy // 1)
                self.sprite.rect.y += dy // 1

        elif self.enemy_time >= 1 + random.random():
            self.enemy_time = 0
            if random.randint(1, 100) <= 50:
                self.moving_to[0] = s['x']
                self.moving_to[1] = s['y']
            else:
                self.moving_to[0] = random.randint(510, 1410)
                self.moving_to[1] = random.randint(90, 990)

        self.enemy_time += self.clock.tick() / 1000

    def take_dmg(self, dmg):
        self.hp -= dmg
        if self.hp <= 0:
            self.alive = False
            hitbox_list = entities_on_board.get()
            x, y = random.randint(510, 1410), random.randint(90, 990)
            hitbox_for_enemy = pygame.Rect(x, y, 100, 100)
            hitbox_list.append(Enemy(x, y, "King0", hitbox_for_enemy, 100, 1, 50))
            painter.shaking_screen_x, painter.shaking_screen_y = 0, 0
            entities_on_board.update(hitbox_list)
