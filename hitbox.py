import pygame


class Hitbox:
    def __init__(self, owner_id, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.owner = owner_id
