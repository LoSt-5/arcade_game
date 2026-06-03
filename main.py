import pygame

from arcade import common
from arcade.menu import RetroArcade

common.init_fonts()
pygame.display.set_caption("RETRO ARCADE COLLECTION '80s")

if __name__ == "__main__":
    RetroArcade().run()
