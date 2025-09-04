import pygame
import os

pygame.mixer.init()

WHITE = (255, 247, 228)
Off_White  = (217, 200, 191)

# Get base directory (same folder as this file)
BASE_DIR = os.path.dirname(__file__)

# Paths for assets
FONT_PATH = os.path.join(BASE_DIR, "BlockBlueprint.ttf")
CLICK_SOUND_PATH = os.path.join(BASE_DIR, "mixkit-game-click-1114.wav")

class Button:
    def __init__(self, x, y, image_path, text, font_size, scale_x, scale_y):
        # Fix: Make image_path relative to project root if not absolute
        if not os.path.isabs(image_path):
            # Try relative to project root
            project_root = os.path.dirname(os.path.dirname(__file__))
            abs_path = os.path.join(project_root, image_path)
        else:
            abs_path = image_path
        if not os.path.exists(abs_path):
            # Fallback: try relative to this file
            abs_path = os.path.join(BASE_DIR, os.path.basename(image_path))
        temp = pygame.image.load(abs_path)
        self.image = pygame.transform.smoothscale(temp, (scale_x, scale_y))
        self.rect  = self.image.get_rect(topleft=(x, y))

        self.text = text

        # Load font safely
        if os.path.exists(FONT_PATH):
            self.font = pygame.font.Font(FONT_PATH, font_size)
        else:
            print("⚠️ BlockBlueprint.ttf not found, using Arial instead.")
            self.font = pygame.font.SysFont("Arial", font_size)

        # Render initial text
        self.text_surface = self.font.render(text, True, WHITE)
        self.text_rect = self.text_surface.get_rect(center=self.rect.center)

        self.amClicked = False

        # Load sound safely
        if os.path.exists(CLICK_SOUND_PATH):
            self.Click_Sound = pygame.mixer.Sound(CLICK_SOUND_PATH)
        else:
            print("⚠️ Click sound file not found.")
            self.Click_Sound = None

        if self.Click_Sound:
            self.Click_Sound.set_volume(0.5)

    def is_hovered(self, event):
        if event.type == pygame.MOUSEMOTION and self.rect.collidepoint(event.pos):
            self.text_surface = self.font.render(self.text, True, Off_White)
            return True
        else:
            self.text_surface = self.font.render(self.text, True, WHITE)
            return False

    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos):
            if self.Click_Sound:
                self.Click_Sound.play()
            return True
        return False

    def display(self, screen):
        screen.blit(self.image, self.rect)
        screen.blit(self.text_surface, self.text_rect)
