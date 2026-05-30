hitbox_list = []


def update(h_list: list):
    global hitbox_list
    hitbox_list = h_list.copy()


def get():
    return hitbox_list.copy()


def remove_dead():
    global hitbox_list
    hitbox_list = [enemy for enemy in hitbox_list if getattr(enemy, 'alive', True)]
