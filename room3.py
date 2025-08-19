import pygame
import sys

def run_room3():
    pygame.init()

    WIDTH, HEIGHT = 800, 600
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Room 3")

    clock = pygame.time.Clock()
    FPS = 60

    room3 = pygame.image.load("assets/backgrounds/room3_dreamcore.png")
    room3 = pygame.transform.scale(room3, (WIDTH, HEIGHT))

    door_img = pygame.image.load("assets/objects/door2.png")
    door_img = pygame.transform.scale(door_img, (150, 200))
    door_rect = door_img.get_rect(topleft=(650, 400))

    walk_sprites = []
    for i in range(1, 8):
        img = pygame.image.load(f"assets/characters/Walk ({i}).png")
        img = pygame.transform.scale(img, (90, 100))
        walk_sprites.append(img)

    player_index = 0
    player_img = walk_sprites[player_index]
    player_rect = player_img.get_rect(topleft=(100, 450))

    player_speed = 5
    jump = False
    velocity_y = 0
    gravity = 1

    puzzle_solved = False
    puzzle_active = False
    wrong_attempt = False

    puzzle_piece_img = pygame.image.load("assets/objects/candle.png")
    puzzle_piece_img = pygame.transform.scale(puzzle_piece_img, (60, 70))
    puzzle_piece_rect = puzzle_piece_img.get_rect(topleft=(400, 500))
    puzzle_piece_collected = False

    font = pygame.font.Font(None, 32)

    def draw_puzzle():
        pygame.draw.rect(screen, (40, 40, 40), (150, 150, 500, 300))
        pygame.draw.rect(screen, (255, 255, 255), (150, 150, 500, 300), 4)

        question = "What does 'def' mean in Python?"
        q_surface = font.render(question, True, (255, 255, 255))
        screen.blit(q_surface, (170, 180))

        options = [("Define a function", True), ("Delete variable", False), ("Default loop", False)]
        for i, (text, is_correct) in enumerate(options):
            color = (200, 200, 200)
            text_surface = font.render(text, True, color)
            screen.blit(text_surface, (200, 230 + i * 50))

            rect = pygame.Rect(190, 230 + i * 50, 250, 40)
            if rect.collidepoint(pygame.mouse.get_pos()):
                pygame.draw.rect(screen, (100, 100, 100), rect, 2)

        if wrong_attempt:
            wrong_text = font.render("Wrong answer! Try again.", True, (255, 100, 100))
            screen.blit(wrong_text, (170, 360))

    def handle_puzzle_click(pos):
        nonlocal puzzle_solved, puzzle_active, wrong_attempt
        options = [("Define a function", True), ("Delete variable", False), ("Default loop", False)]
        for i, (text, correct) in enumerate(options):
            rect = pygame.Rect(190, 230 + i * 50, 250, 40)
            if rect.collidepoint(pos):
                if correct:
                    puzzle_solved = True
                    puzzle_active = False
                    wrong_attempt = False
                else:
                    wrong_attempt = True

    while True:
        screen.fill((0, 0, 0))
        screen.blit(room3, (0, 0))

        keys = pygame.key.get_pressed()
        if not puzzle_active:
            if keys[pygame.K_LEFT]:
                player_rect.x -= player_speed
            if keys[pygame.K_RIGHT]:
                player_rect.x += player_speed
            if not jump and keys[pygame.K_UP]:
                jump = True
                velocity_y = -15
            if jump:
                player_rect.y += velocity_y
                velocity_y += gravity
                if player_rect.y >= 450:
                    player_rect.y = 450
                    jump = False

        if keys[pygame.K_LEFT] or keys[pygame.K_RIGHT]:
            player_index += 0.2
            if player_index >= len(walk_sprites):
                player_index = 0
        else:
            player_index = 0
        player_img = walk_sprites[int(player_index)]

        screen.blit(player_img, player_rect)

        if not puzzle_piece_collected:
            screen.blit(puzzle_piece_img, puzzle_piece_rect)
            if player_rect.colliderect(puzzle_piece_rect):
                puzzle_active = True
                puzzle_piece_collected = True

        screen.blit(door_img, door_rect)
        if player_rect.colliderect(door_rect) and puzzle_solved:
            print("Room 3 complete! Game Done or go to next.")
            break  # Exit the loop and return to game.py

        if puzzle_active:
            draw_puzzle()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if puzzle_active and event.type == pygame.MOUSEBUTTONDOWN:
                handle_puzzle_click(pygame.mouse.get_pos())

        pygame.display.update()
        clock.tick(FPS)

    pygame.quit()
