#%%

import asyncio
import pygame
import spritesheet
from buttons import Button

pygame.init()

WIDTH = 800
HEIGHT = 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Blake's PyGame")

sprite = pygame.image.load('gradsprite.png').convert_alpha() #handles transparency
sprite_sheet = spritesheet.SpriteSheet(sprite)

# Button attributes
MAIN_BUTTON_WIDTH =350
MAIN_BUTTON_HEIGHT = 150

LINKEDIN_IMG = pygame.transform.scale(pygame.image.load("images/linkedinbutton.png"), (MAIN_BUTTON_WIDTH, MAIN_BUTTON_HEIGHT))
GITHUB_IMG = pygame.transform.scale(pygame.image.load("images/githubbutton.png"), (MAIN_BUTTON_WIDTH, MAIN_BUTTON_HEIGHT))
RESUME_IMG = pygame.transform.scale(pygame.image.load("images/resumebutton.png"), (MAIN_BUTTON_WIDTH, MAIN_BUTTON_HEIGHT))
BIO_IMG = pygame.transform.scale(pygame.image.load("images/biographybutton.png"), (MAIN_BUTTON_WIDTH, MAIN_BUTTON_HEIGHT))

# Button(x,y,img,scale)
bio_button = Button(WIDTH/2 - MAIN_BUTTON_WIDTH/2, HEIGHT - MAIN_BUTTON_HEIGHT*4, BIO_IMG, 1)
github_button = Button(WIDTH/2 - MAIN_BUTTON_WIDTH/2, HEIGHT - MAIN_BUTTON_HEIGHT*2, GITHUB_IMG, 1)
resume_button = Button(WIDTH/2 - MAIN_BUTTON_WIDTH/2, HEIGHT - MAIN_BUTTON_HEIGHT*3, RESUME_IMG, 1)
linkedin_button = Button(WIDTH/2 - MAIN_BUTTON_WIDTH/2, HEIGHT - MAIN_BUTTON_HEIGHT, LINKEDIN_IMG, 1)

BG = pygame.transform.scale(pygame.image.load("images/background.png"), (WIDTH, HEIGHT))

# Create animation list
animation_list = [] # Master list
animation_steps = [3, 2, 1, 2]
action = 0
last_update = pygame.time.get_ticks()
animation_cooldown = 75
step_counter = 0

for animation in animation_steps:
    temp_img_list = []
    for _ in range(animation):
        temp_img_list.append(sprite_sheet.get_image(step_counter, 32, 32, 5))
        step_counter+=1
    animation_list.append(temp_img_list)



async def main(): 
    global action
    run = True
    last_update = pygame.time.get_ticks()
    frame = 0

    # Player attributes
    speed = 0.08
    sprite_pos = pygame.Vector2(10, 10)
    mouse_x, mouse_y = pygame.Vector2(pygame.mouse.get_pos())

    while run:
        # update background
        screen.fill("green")
        screen.blit(BG, (0,0))
        #update animation- current time
        current_time = pygame.time.get_ticks()

        mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
        sprite_pos += (mouse_pos - sprite_pos) * speed

        if current_time - last_update >= animation_cooldown:
            frame += 1
            if frame >= len(animation_list[action]):
                frame = 0
            last_update = current_time

        # show frame image
        screen.blit(animation_list[action][frame], (int(sprite_pos.x), int(sprite_pos.y)))
        # show button images
        bio_button.draw_button(screen)
        resume_button.draw_button(screen)
        github_button.draw_button(screen)
        linkedin_button.draw_button(screen)

        # EVENT HANDLER
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_s and action > 0: # DOWN
                    action -=1
                    frame = 0
                if event.key == pygame.K_w and action < len(animation_list) - 1: # UP
                    action +=1
                    frame = 0

        pygame.display.update()

        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())