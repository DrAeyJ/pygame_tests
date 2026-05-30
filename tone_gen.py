import json
import time
import pygame
import numpy as np

sample_rate_ = 16000
frame_size_ = 1024


def generate_tone(frequency=440, duration=1.0, sample_rate=44100, volume=0.05):
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    waveform = volume * np.sin(2 * np.pi * frequency * t)
    waveform = np.int16(waveform * 32767)
    waveform = np.column_stack((waveform, waveform))

    return pygame.sndarray.make_sound(waveform)


def encode_phrase(phrase, code, dur):
    s = json.load(open('../test/code.json'))
    for i in phrase.lower():
        if i not in s[code] and i != ' ':
            generate_tone(frequency=80, duration=dur).play()
            generate_tone(frequency=120, duration=dur).play()
        elif i != ' ':
            generate_tone(frequency=int(s[code][i] - 20), duration=dur).play()
            generate_tone(frequency=int(s[code][i] + 20), duration=dur).play()
        elif i == ' ':
            generate_tone(frequency=380, duration=dur).play()
            generate_tone(frequency=420, duration=dur).play()
        time.sleep(dur)
