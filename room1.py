import pygame
import sys

def run_room1(screen, clock):
    # Screen
    WIDTH, HEIGHT = 800, 600

    # Background
    room1 = pygame.image.load("assets/backgrounds/room1_witchy.png")
    room1 = pygame.transform.scale(room1, (WIDTH, HEIGHT))

    # Door
    door_img = pygame.image.load("assets/objects/door.png")
    door_img = pygame.transform.scale(door_img, (150, 200))
    door_rect = door_img.get_rect(topleft=(650, 400))

    # Character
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

    # Puzzle
    puzzle_solved = False
    puzzle_active = False
    wrong_attempt = False

    # Puzzle item (key)
    puzzle_piece_img = pygame.image.load("assets/objects/key.png")
    puzzle_piece_img = pygame.transform.scale(puzzle_piece_img, (50, 50))
    puzzle_piece_rect = puzzle_piece_img.get_rect(topleft=(400, 500))
    puzzle_piece_collected = False

    font = pygame.font.Font(None, 32)

    def draw_puzzle():
        pygame.draw.rect(screen, (40, 40, 40), (150, 150, 500, 300))
        pygame.draw.rect(screen, (255, 255, 255), (150, 150, 500, 300), 4)
        question = "Which keyword is used to create a loop in Python?"
        q_surface = font.render(question, True, (255, 255, 255))
        screen.blit(q_surface, (170, 180))

        options = [("while", True), ("function", False), ("loop", False)]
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
        options = [("while", True), ("function", False), ("loop", False)]
        for i, (text, correct) in enumerate(options):
            rect = pygame.Rect(190, 230 + i * 50, 250, 40)
            if rect.collidepoint(pos):
                if correct:
                    puzzle_solved = True
                    puzzle_active = False
                    wrong_attempt = False
                else:
                    wrong_attempt = True

    # Game loop
    running = True
    while running:
        screen.fill((0, 0, 0))
        screen.blit(room1, (0, 0))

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

        # Animate
        if keys[pygame.K_LEFT] or keys[pygame.K_RIGHT]:
            player_index += 0.2
            if player_index >= len(walk_sprites):
                player_index = 0
        else:
            player_index = 0
        player_img = walk_sprites[int(player_index)]

        screen.blit(player_img, player_rect)

        # Puzzle item
        if not puzzle_piece_collected:
            screen.blit(puzzle_piece_img, puzzle_piece_rect)
            if player_rect.colliderect(puzzle_piece_rect):
                puzzle_active = True
                puzzle_piece_collected = True

        # Door logic
        screen.blit(door_img, door_rect)
        if player_rect.colliderect(door_rect) and puzzle_solved:
            print("Room 1 complete! Proceed to Room 2.")
            running = False  # 🟢 exit loop and go to next room

        if puzzle_active:
            draw_puzzle()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if puzzle_active and event.type == pygame.MOUSEBUTTONDOWN:
                handle_puzzle_click(pygame.mouse.get_pos())

        pygame.display.update()
        clock.tick(60)

    # 🟩 Once Room 1 is finished, return to game.py
    return
