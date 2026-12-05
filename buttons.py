import pygame

class Button:
    def __init__(self, x, y, image, scale):
        width = image.get_width()
        height = image.get_height()
        self.image = pygame.transform.scale(image, (int(width * scale), int(height*scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        visible_bounds = self.image.get_bounding_rect(min_alpha=128)
        self.hitbox = visible_bounds.move(self.rect.x, self.rect.y)
        self.clicked = False
    
    def draw_button(self, screen):
        btn_action = False
        pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(pos) == True:
            if pygame.mouse.get_pressed()[0] == True and self.clicked == False:
                self.clicked = True
                btn_action = True

        if pygame.mouse.get_pressed()[0] == False:
                self.clicked = False

        #draw button
        screen.blit(self.image, (self.rect.x, self.rect.y))
        return btn_action

class CloseVisualizer(Exception):
    pass