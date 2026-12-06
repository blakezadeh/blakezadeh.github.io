#%%

import asyncio
import pygame
import spritesheet
import random
from buttons import Button, CloseVisualizer
from chatbox import Chatbox
pygame.init()

# Load music for quick game
ken_carson = pygame.mixer.Sound("music.ogg")
ken_carson.set_volume(.4)
ken_carson.fadeout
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
    "",
    "",
   "",
    "",
]

menu_buttons = [
    Button(button_x, button_top + i * MAIN_BUTTON_HEIGHT, image, 1) for i, image in enumerate(button_images)
]

#quick games button
QUICK_IMG = pygame.transform.scale(pygame.image.load("images/quickgame.png"), (MAIN_BUTTON_WIDTH, MAIN_BUTTON_HEIGHT))
quick_button = Button(WIDTH - 160, 5, QUICK_IMG, 0.5)

# Log in button
LOGIN_IMG = pygame.transform.scale(pygame.image.load("images/login.png"), (MAIN_BUTTON_WIDTH, MAIN_BUTTON_HEIGHT))
login_button = Button(5, 5, LOGIN_IMG, 0.25)

# Sign up button
SIGNUP_IMG = pygame.transform.scale(pygame.image.load("images/signup.png"), (MAIN_BUTTON_WIDTH, MAIN_BUTTON_HEIGHT))
signup_button = Button(5, 50, SIGNUP_IMG, 0.25)

# X button
X_BUTTON = pygame.transform.scale(pygame.image.load("images/xbutton.png"), (100, 100))
x_button = Button(5, 5, X_BUTTON, 0.5)

# enable/disable cursor button
cursor_size = 90
ENABLE_CURSOR_IMG = pygame.transform.scale(pygame.image.load("images/enablecursor.png").convert_alpha(),(cursor_size, cursor_size))
DISABLE_CURSOR_IMG = pygame.transform.scale(pygame.image.load("images/disablecursor.png").convert_alpha(),(cursor_size, cursor_size))
cursor_options = [DISABLE_CURSOR_IMG, ENABLE_CURSOR_IMG]
enable_cursor = Button(WIDTH - cursor_size - 16, HEIGHT - cursor_size - 16, ENABLE_CURSOR_IMG, 1)

#quick sort visualizer button
QUICKSORT_IMG = pygame.transform.scale(pygame.image.load("images/quicksortbutton.png").convert_alpha(),(cursor_size, cursor_size))
quicksort_button = Button(WIDTH - cursor_size, HEIGHT - 700, QUICKSORT_IMG, 1)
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

def follow_cursor(sprite_pos, sprite_rect, speed, buttons, sprite_bounds, is_enabled):
    if is_enabled: 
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

def quicksort_visualizer(screen, heights):
    screen.fill("black")
    pygame.display.flip()

    for i, height in enumerate(heights):
        pygame.draw.rect(screen, "white", (40 + i * 36, 600 - height, 28, height))
    
# quicksort algorithm
async def quicksort(screen, heights, before=(), after=()):
    if len(heights) <= 1:
        return heights

    pivot = heights[-1]
    rectangles_lower = []
    rectangles_greater = []
    
    for i, item in enumerate(heights[:-1]):
        if item > pivot:
            rectangles_greater.append(item)
        else:
            rectangles_lower.append(item)

        remaining = heights[i + 1:-1]
        bars = [
            *before, *rectangles_lower, pivot,
            *rectangles_greater, *remaining, *after,
        ]
        quicksort_visualizer(screen, bars)
        if x_button.draw_button(screen):
            raise CloseVisualizer
        pygame.display.flip()
        await asyncio.sleep(0.1)

    sorted_lower = await quicksort(screen, rectangles_lower, before, [pivot, *rectangles_greater, *after])
    sorted_greater = await quicksort(screen, rectangles_greater, [*before, *sorted_lower, pivot], after)
    return sorted_lower + [pivot] + sorted_greater
    
    

async def cutscene1():
    screen.fill("black")
    frame = 0
    screen.blit(pygame.transform.scale_by(animation_list[1][1], 4), (90, 100))
    sprite_rect = animation_list[action][frame].get_rect(topleft=(520,150))
    chatbox.draw(screen, "What up dude", sprite_rect)
    ken_carson.play()
    pygame.display.flip()
    await asyncio.sleep(2)
    ken_carson.stop()
    await cutscene2()

async def cutscene2():
    screen.fill("blue")
    frame = 0
    screen.blit(pygame.transform.scale_by(animation_list[1][1], 4), (90, 100))
    sprite_rect = animation_list[action][frame].get_rect(topleft=(520,150))
    chatbox.draw(screen, "What up dude", sprite_rect)
    ken_carson.play()
    pygame.display.flip()
    await asyncio.sleep(2)
    ken_carson.stop()

async def main(): 
    global action
    run = True
    last_update = pygame.time.get_ticks()
    
    ## RECTANGLES FOR LOG IN SCREEN
    text_font = pygame.font.Font(None, 36)
    input_rect = pygame.Rect(100, 100, 100, 35)
    color = pygame.Color('green')
    cursor_enabled = True
    frame = 0
    # Player attributes
    speed = 0.08
    sprite_pos = pygame.Vector2(10, 10)
    sprite_rect = animation_list[action][frame].get_rect(topleft=(10,10))
    sprite_bounds = animation_list[action][frame].get_bounding_rect(min_alpha=128)

    username = ""
    password = ""

    scene = "menu"
    
    login_clicked = False
    num_of_rectangles = 20
    rectangles = []

    for i in range(num_of_rectangles):
        rectangles.append(random.randint(40, 550))

    while run:
        # update background
        screen.fill("green")
        screen.blit(BG, (0,0))
        #update animation- current time
        current_time = pygame.time.get_ticks()
        
        #Log in button
        login_button.draw_button(screen)
        signup_button.draw_button(screen)
        if enable_cursor.draw_button(screen):
            cursor_enabled = not cursor_enabled
            enable_cursor.image = cursor_options[int(cursor_enabled)]

        follow_cursor(sprite_pos, sprite_rect, speed, menu_buttons, sprite_bounds, cursor_enabled)

        mouse_pos = pygame.mouse.get_pos()

        if current_time - last_update >= animation_cooldown:
            frame += 1
            if frame >= len(animation_list[action]):
                frame = 0
            last_update = current_time

        # show frame image
        screen.blit(animation_list[action][frame], sprite_rect)

        # render user text



        #show buttons
        for button in menu_buttons:
            button.draw_button(screen)

        #try except for x button in quicksort()
        #quick game button
        if quick_button.draw_button(screen): #draw button handsles drawing and clicking
            scene = "cutscene"

        if quicksort_button.draw_button(screen):
            try:
                rectangles = await quicksort(screen, rectangles)
            except CloseVisualizer:
                pass
            
        
        for button, message in zip(menu_buttons, hover_messages):
            if button.hitbox.collidepoint(mouse_pos):
                chatbox.draw(screen, message, sprite_rect)
                break
        # EVENT HANDLER
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if input_rect.collidepoint(event.pos):
                    login_clicked = true

            if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_BACKSPACE:
                        username = username[:-1]
                    else:
                        username += event.unicode
                # if event.key == pygame.K_s and action > 0: # DOWN
                #     action -=1
                #     frame = 0
                # if event.key == pygame.K_w and action < len(animation_list) - 1: # UP
                #     action +=1
                #     frame = 0
                # if event.type == pygame.KEYDOWN:


        pygame.draw.rect(screen, color, input_rect, 2)
        text_surface = text_font.render(username, True, (0,0,0))
        screen.blit(text_surface, (input_rect.x+5, input_rect.y+5))

        input_rect.w = max(400, text_surface.get_width() + 10)

        if scene == "cutscene":
            await cutscene1()
            scene = "gameintro"
        if scene == "quicksortvisualizer":
            quicksort_visualizer(screen, rectangles)

        pygame.display.update()

        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())