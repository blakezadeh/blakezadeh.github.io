import pygame


class Chatbox:
    def __init__(self, image_path):
        image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(image, (260, 120))
        self.font = pygame.font.Font(None, 22)

    def draw(self, screen, message, sprite_rect):
        # Position the bubble above the sprite.
        box_rect = self.image.get_rect(
            midbottom=(sprite_rect.centerx, sprite_rect.top + 8)
        )
        box_rect.clamp_ip(screen.get_rect())
        screen.blit(self.image, box_rect)

        # Center the text in the white area, a little above the tail.
        text = self.font.render(message, True, "black")
        text_rect = text.get_rect(center=(box_rect.centerx, box_rect.centery - 10))
        screen.blit(text, text_rect)