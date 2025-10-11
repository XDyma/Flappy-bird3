
from pygame import *
from random import randint

import sounddevice as sd
import numpy as np

sr = 16000
block = 100
mic_level = 0.0
THRESH = 0.008

def audio_cb(indata, time, status):
    global mic_level
    if status:
        return
    rms = float(np.sqrt(np.mean(indata**2)))
    mic_level = 0.85 * mic_level + 0.15 rms
init()
WIDTH = 1200
HEIGHT = 800
window = display.set_mode((WIDTH, HEIGHT))
clock = time.Clock()

# Загрузка изображений
bird_img = transform.scale(image.load("images/img2.png").convert_alpha(), (120, 120))
pipe_img = transform.scale(image.load("images/98465342.png").convert_alpha(), (140, 500))
bg_img = transform.scale(image.load("images/img0.png").convert_alpha(), (1200, 800))


pipe_flipped_img = transform.flip(pipe_img, False, True)




player_rect = bird_img.get_rect(topleft=(150, HEIGHT // 2 - 100))

def generate_pipes(count, pipe_width=140, gap=280, min_height=50, max_height=440, distance=650):
    pipes = []
    start_x = WIDTH
    for _ in range(count):
        height = randint(min_height, max_height)
        top_pipe = Rect(start_x, 0, pipe_width, height)
        bottom_pipe = Rect(start_x, height + gap, pipe_width, HEIGHT - (height + gap))
        pipes.extend([top_pipe, bottom_pipe])
        start_x += distance
    return pipes

pipes = generate_pipes(8)  # стартовые трубы
main_font = font.Font(None, 100)
score = 0
lose = False
y_vel = 2

with sd.InputStream(samplerate=sr, channels=1, blocksize=block, callback=audio_cb)

while True:
    for e in event.get():
        if e.type == QUIT:
            quit()

    window.blit(bg_img, (0, 0))
    window.blit(bird_img, player_rect.topleft)

    for pipe in pipes[:]:
        if not lose:
            pipe.x -= 8

        if pipe.y == 0:
            window.blit(pipe_flipped_img, pipe.topleft)
        else:
            window.blit(pipe_img, pipe.topleft)

        if pipe.x <= -pipe.width:
            pipes.remove(pipe)
            score += 0.5

        if player_rect.colliderect(pipe):
            lose = True

    if len(pipes) < 8:
        pipes += generate_pipes(2)

    score_text = main_font.render(f'{int(score)}', True, 'black')
    center_text = WIDTH // 2 - score_text.get_width() // 2
    window.blit(score_text, (center_text, 40))

    keys = key.get_pressed()
    if mic_level > THRESH and not lose:
        player_rect.y -= 15
    else:
        player_rect.y += 6

    if keys[K_r] and lose:
        lose = False
        score = 0
        pipes = generate_pipes(8)
        player_rect.y = HEIGHT // 2 - 100
        y_vel = 2

    if player_rect.y >= HEIGHT - player_rect.h:
        lose = True

    if lose:
        player_rect.y += y_vel
        y_vel *= 1.1

    display.update()
    clock.tick(60)
