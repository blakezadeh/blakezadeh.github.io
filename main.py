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

frame_0 = sprite_sheet.get_image(0, 227, 309, 1)
frame_1 = sprite_sheet.get_image(1, 227, 309, 1)
frame_2 = sprite_sheet.get_image(2, 227, 309, 1)
frame_3 = sprite_sheet.get_image(3, 227, 309, 1)

async def main(): 
    run = True
    while run:
        # update background
        screen.fill("green")

        # show frame image
        screen.blit(frame_0, (0, 0))
        screen.blit(frame_1, (170, 0))
        screen.blit(frame_2, (340, 0))
        screen.blit(frame_3, (510, 0))

        # EVENT HANDLER
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break

        pygame.display.update()

        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())