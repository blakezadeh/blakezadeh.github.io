#%%

import asyncio
import pygame
import spritesheet

pygame.init()

WIDTH = 1000
HEIGHT = 1000

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Blake's PyGame")

sprite = pygame.image.load('gradsprite.png').convert_alpha() #handles transparency
sprite_sheet = spritesheet.SpriteSheet(sprite)


BG = (50, 50, 50)

# Create animation list
animation_list = []
animation_steps = 4
animation_cooldown = 500 #half a second

for x in range(animation_steps):
    animation_list.append(sprite_sheet.get_image(x, 227, 309, 1))

async def main(): 
    run = True
    last_update = pygame.time.get_ticks()
    frame = 0
    while run:
        # update background
        screen.fill("green")

        #update animation- current time
        current_time = pygame.time.get_ticks()
        if current_time - last_update >= animation_cooldown:
            frame += 1
            if frame >= len(animation_list):
                frame = 0
            last_update = current_time

        # show frame image
        screen.blit(animation_list[frame], (0, 0))

        # EVENT HANDLER
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break

        pygame.display.update()

        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())