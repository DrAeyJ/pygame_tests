import json
import pygame

eventing_flag = True


def eventing(events_list, i):
    if eventing_flag:
        with open('stats.json') as stats_f:
            s = json.load(stats_f)
            stats_f.close()

        if i.type == pygame.QUIT:
            s['events_list'].append("quit")

        if i.type == pygame.KEYDOWN:
            s['events_list'].append(f"key_pressed-{i.key}")
        if i.type == pygame.KEYUP:
            if f"key_pressed-{i.key}" in events_list:
                s['events_list'].remove(f"key_pressed-{i.key}")

        with open('stats.json', 'w') as stats_f:
            json.dump(s, stats_f)
            stats_f.close()


def disable_eventing():
    global eventing_flag
    eventing_flag = False
    with open('stats.json') as stats_f:
        s = json.load(stats_f)
        stats_f.close()
    s['events_list'] = []
    with open('stats.json', 'w') as stats_f:
        json.dump(s, stats_f)
        stats_f.close()


def enable_eventing():
    global eventing_flag
    eventing_flag = True
