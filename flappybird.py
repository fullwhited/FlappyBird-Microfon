from random import randint
from pygame import *

init()
window_size = 1200, 800
window = display.set_mode(window_size)
clock = time.Clock()

player_rect = Rect(80, 200, 80, 80)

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

my_font = font.SysFont('arial', 120)
game_over = False

pipes = generate_pipes(150)
pipe_speed = 8

while True:
    for e in event.get():
        if e.type == QUIT:
            quit()
            raise SystemExit

    window.fill('sky blue')
    draw.rect(window, 'yellow', player_rect)

    for pipe in pipes[:]:
        if not game_over:
            pipe.x -= pipe_speed
        draw.rect(window, 'green', pipe)
        if pipe.x < -100:
            pipes.remove(pipe)
        if not game_over and player_rect.colliderect(pipe):
            game_over = True

    if not game_over:
        keys = key.get_pressed()
        if keys[K_w]:
            player_rect.y -= 5
        if keys[K_s]:
            player_rect.y += 5
    else:
        window.blit(text, text.get_rect(center=(600, 350)))

    display.update()
    clock.tick(60)
