#%%

import asyncio
import pygame
import spritesheet
from buttons import Button
from chatbox import Chatbox
pygame.init()

# Load music for quick game
ken_carson = pygame.mixer.Sound("Ken Carson - fw00 (Official Audio).mp3")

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

button_images = [BIO_IMG, RESUME_IMG, GITHUB_IMG, LINKEDIN_IMG]
button_x = (WIDTH - MAIN_BUTTON_WIDTH) // 2
button_top = HEIGHT - MAIN_BUTTON_HEIGHT * len(button_images)

#Chatbox for buttons
chatbox = Chatbox("images/chat.png")
hover_messages = [
    "DTX, 22, 6 foot 2",
    "Take it with a grain of salt",
    "I havent checked it myself",
    "Lets connect lowkey",
]

menu_buttons = [
    Button(button_x, button_top + i * MAIN_BUTTON_HEIGHT, image, 1) for i, image in enumerate(button_images)
]

#quick games button
QUICK_IMG = pygame.transform.scale(pygame.image.load("images/quickgame.png"), (MAIN_BUTTON_WIDTH, MAIN_BUTTON_HEIGHT))
quick_button = Button(WIDTH - 160, HEIGHT - 810, QUICK_IMG, 0.5)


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

def follow_cursor(sprite_pos, sprite_rect, speed, buttons, sprite_bounds):
    mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
    target_pos = mouse_pos - pygame.Vector2(sprite_rect.width // 2,sprite_rect.height // 2,)
    movement = (target_pos - sprite_pos) * speed
    for button in buttons:
        if movement.y < 0 and sprite_bounds.move(sprite_rect.x, sprite_rect.y - 1).colliderect(button.hitbox):
            movement.x = -abs(movement.y) if sprite_bounds.centerx + sprite_rect.x < button.hitbox.centerx else abs(movement.y)
    # Take small steps so the sprite can't jump through a button.
    steps = int(max(abs(movement.x), abs(movement.y))) + 1
    step = movement / steps

    for _ in range(steps):
        for axis_step in (pygame.Vector2(step.x, 0), pygame.Vector2(0, step.y)):
            next_pos = sprite_pos + axis_step
            next_topleft = (int(next_pos.x), int(next_pos.y))
            next_hitbox = sprite_bounds.move(next_topleft)

            if any(next_hitbox.colliderect(button.hitbox) for button in buttons):
                continue

            sprite_pos.update(next_pos.x, next_pos.y)
            sprite_rect.topleft = next_topleft

def cutscene1():
    frame = 0
    screen.blit(pygame.transform.scale_by(animation_list[1][1], 4), (90, 100))
    sprite_rect = animation_list[action][frame].get_rect(topleft=(520,150))
    ken_carson.play()
    chatbox.draw(screen, "What up dude", sprite_rect)
    pygame.display.update()


async def main(): 
    global action
    run = True
    last_update = pygame.time.get_ticks()
    frame = 0

    # Player attributes
    speed = 0.08
    sprite_pos = pygame.Vector2(10, 10)
    sprite_rect = animation_list[action][frame].get_rect(topleft=(10,10))
    sprite_bounds = animation_list[action][frame].get_bounding_rect(min_alpha=128)

    scene = "menu"

    while run:
        # update background
        screen.fill("green")
        screen.blit(BG, (0,0))
        #update animation- current time
        current_time = pygame.time.get_ticks()

        follow_cursor(sprite_pos, sprite_rect, speed, menu_buttons, sprite_bounds)
        mouse_pos = pygame.mouse.get_pos()

        if current_time - last_update >= animation_cooldown:
            frame += 1
            if frame >= len(animation_list[action]):
                frame = 0
            last_update = current_time

        # show frame image
        screen.blit(animation_list[action][frame], sprite_rect)

        #show buttons
        for button in menu_buttons:
            button.draw_button(screen)

        #quick game button
        if quick_button.draw_button(screen): #draw button handsles drawing and clicking
            scene = "cutscene"
        
        for button, message in zip(menu_buttons, hover_messages):
            if button.hitbox.collidepoint(mouse_pos):
                chatbox.draw(screen, message, sprite_rect)
                break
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
        if scene == "cutscene":
            screen.fill("black")
            cutscene1()
        pygame.display.update()

        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())