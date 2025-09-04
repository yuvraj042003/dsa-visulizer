import pygame
import math
import os

pygame.init()

# Get base directory (where this script is located)
BASE_DIR = os.path.dirname(__file__)  
FONT_PATH = os.path.join(BASE_DIR, "BlockBlueprint.ttf")

# Safe font loader with fallback
def load_font(size):
    if os.path.exists(FONT_PATH):
        return pygame.font.Font(FONT_PATH, size)
    else:
        print("⚠️ BlockBlueprint.ttf not found, using Arial instead.")
        return pygame.font.SysFont("Arial", size)

# Screen size
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600

# Colors
GREY  = (217, 200, 191)
WHITE = (255, 247, 228)
DED_GREEN =(179, 227, 218)
PURPLE= (176,169, 228)
BLACK_1=(40, 40, 46)
MAROON=(108, 86, 113)
L_GREEN=(176, 235, 147)
D_GREEN=(135, 168,137 )
PINK=(254, 170, 228)
L_RED=(249, 130, 132)
D_RED=(248, 32, 36)
YELLOW=(255, 247, 160)
GREY_2=(116, 112, 112)
CREAM = (229, 220, 198)
GREEN = (0, 255, 0)
BLACK_2= (60, 60, 68)

GRID_SIZE=15
Dark_Mode= False

# Use load_font everywhere
FONT_S1 = load_font(64)
FONT_S2 = load_font(48)
FONT_S3 = load_font(32)
FONT_S4 = load_font(24)

# Remove debug prints
