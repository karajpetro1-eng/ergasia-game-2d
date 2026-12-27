import pygame
import sys
from settings import *
from sprites import Player, Star, Enemy

def draw_text(screen, text, size, color, x, y):
    font = pygame.font.SysFont("arial", size, bold=True)
    surface = font.render(text, True, color)
    rect = surface.get_rect(center=(x, y))
    screen.blit(surface, rect)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Συλλογή Αστεριών - Εργασία Python")
    clock = pygame.time.Clock()

    player = Player()
    star = Star()
    enemies = pygame.sprite.Group()
    for _ in range(5):
        enemies.add(Enemy())

    all_sprites = pygame.sprite.Group(player, star, *enemies)
    score = 0
    state = "START"

    while True:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if state in ("START", "GAME_OVER", "WIN") and event.key == pygame.K_SPACE:
                    score = 0
                    player.rect.center = (WIDTH // 2, HEIGHT - 50)
                    star.respawn()
                    for e in enemies:
                        e.reset()
                    state = "PLAY"

        screen.fill(BLACK)

        if state == "START":
            draw_text(screen, "ΣΥΛΛΟΓΗ ΑΣΤΕΡΙΩΝ", 45, GOLD, WIDTH // 2, HEIGHT // 3)
            draw_text(screen, "Κινήσου με τα Βελάκια. Μάζεψε 100 πόντους!", 24, WHITE, WIDTH // 2, HEIGHT // 2)
            draw_text(screen, "Πάτα SPACE για να ξεκινήσεις", 26, GREEN, WIDTH // 2, HEIGHT * 0.65)

        elif state == "PLAY":
            player.update()
            enemies.update()

            if pygame.sprite.collide_rect(player, star):
                score += 10
                star.respawn()
                if score >= WIN_SCORE:
                    state = "WIN"

            if pygame.sprite.spritecollideany(player, enemies):
                state = "GAME_OVER"

            all_sprites.draw(screen)
            draw_text(screen, f"Πόντοι: {score} / {WIN_SCORE}", 26, WHITE, 120, 30)

        elif state == "WIN":
            draw_text(screen, "ΣΥΓΧΑΡΗΤΗΡΙΑ! ΚΕΡΔΙΣΕΣ!", 45, GREEN, WIDTH // 2, HEIGHT // 2 - 30)
            draw_text(screen, "Πάτα SPACE για νέο παιχνίδι", 25, WHITE, WIDTH // 2, HEIGHT // 2 + 30)

        elif state == "GAME_OVER":
            draw_text(screen, "ΕΧΑΣΕΣ! Χτύπησες σε εχθρό!", 42, RED, WIDTH // 2, HEIGHT // 2 - 30)
            draw_text(screen, "Πάτα SPACE για ξαναπροσπάθεια", 25, WHITE, WIDTH // 2, HEIGHT // 2 + 30)

        pygame.display.flip()

if __name__ == "__main__":
    main()
