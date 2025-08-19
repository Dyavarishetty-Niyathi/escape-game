import pygame
import sys

from room1 import run_room1
from room2 import run_room2
from room3 import run_room3

def show_message(screen, message, font_size=48):
    font = pygame.font.Font(None, font_size)
    text_surface = font.render(message, True, (255, 255, 255))
    text_rect = text_surface.get_rect(center=(400, 250))

    button_font = pygame.font.Font(None, 36)
    button_text = button_font.render("Next", True, (0, 0, 0))
    button_rect = pygame.Rect(350, 350, 100, 50)  # Button dimensions
    button_color = (200, 200, 200)

    waiting = True
    while waiting:
        screen.fill((0, 0, 0))  # Black background
        screen.blit(text_surface, text_rect)

        pygame.draw.rect(screen, button_color, button_rect)
        screen.blit(button_text, button_text.get_rect(center=button_rect.center))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    waiting = False  # Exit loop on click


def main():
    pygame.init()
    WIDTH, HEIGHT = 800, 600
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Escape Python!")
    clock = pygame.time.Clock()

    # Room 1
    run_room1(screen, clock)
    show_message(screen, "Great Escape!!")

    # Room 2
    next_room = run_room2()
    show_message(screen, "Great Escape!!")

    # Room 3
    if next_room == "room3":
        run_room3()
        show_message(screen, "Congratulations! Escaped all the rooms.")

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

