from random import randint
from pygame import *
import sounddevice as sd

init()
window_size = 1200, 800
window = display.set_mode(window_size)
clock = time.Clock()

player_rect = Rect(80, 200, 80, 80)

THRESH = 0.03
IMPULSE = 10
gravity = 0.5

velocity = 0
voice_jump = False
loud_now = False


def audio_callback(indata, frames, time_info, status):
    global voice_jump, loud_now


    volume = (indata[:, 0] ** 2).mean() ** 0.5

    if volume > THRESH:
        if not loud_now:
            voice_jump = True
            loud_now = True
    else:
        loud_now = False


def generate_pipes(count, pipe_width=140, gap=280, min_height=50, max_height=440, distance=650):
    pipes = []
    start_x = window_size[0]
    for i in range(count):
        height = randint(min_height, max_height)
        top_pipe = Rect(start_x, 0, pipe_width, height)
        bottom_pipe = Rect(start_x, height + gap, pipe_width, window_size[1] - (height + gap))
        pipes.extend([top_pipe, bottom_pipe])
        start_x += distance
    return pipes


pipes = generate_pipes(150)
pipe_speed = 8
is_touch = False
touch_point_x = 0
running = True

with sd.InputStream(channels=1, samplerate=44100, blocksize=1024, callback=audio_callback):
    while running:
        for e in event.get():
            if e.type == QUIT:
                running = False

        if voice_jump:
            velocity = -IMPULSE
            voice_jump = False

        velocity += gravity
        player_rect.y += int(velocity)

        if player_rect.top < 0 or player_rect.bottom > window_size[1]:
            velocity = 0
            player_rect.clamp_ip(window.get_rect())

        window.fill('sky blue')
        draw.rect(window, 'yellow', player_rect)

        for pipe in pipes[:]:
            if not is_touch:
                pipe.x -= pipe_speed
            draw.rect(window, 'green', pipe)
            if pipe.x < -140:
                pipes.remove(pipe)
            elif player_rect.colliderect(pipe):
                touch_point_x = pipe.x
                is_touch = True

        if is_touch:
            for pipe in pipes:
                pipe.x += 5
            if pipes[0].x > touch_point_x + 150:
                is_touch = False

        display.update()
        clock.tick(60)

quit()
