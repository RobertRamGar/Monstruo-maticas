import pygame
import sys
from game import Game
from ui import HealthBar, Panel, MessageDisplay

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
background = pygame.image.load("assets/game_background.png").convert()
background = pygame.transform.smoothscale(background, (WIDTH, HEIGHT))
pygame.display.set_caption("Monstruo-máticas")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)
big_font = pygame.font.SysFont(None, 72)

game = Game()
player_panel = Panel(30, 30, 300, 150)
monster_panel = Panel(470, 30, 300, 150) 
player_bar = HealthBar(60, 100, 240, 20, 100)
monster_bar = HealthBar(500, 100, 240, 20, game.monster.max_health)
message_display = MessageDisplay(font)
user_input = ""

running = True
while running:
    dt = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                result = game.process_answer(user_input)
                if result == "correct":
                    message_display.show("Correcto!")
                else:
                    message_display.show("Incorrecto!")
                user_input = ""
            elif event.key == pygame.K_BACKSPACE:
                user_input = user_input[:-1]
            elif event.unicode.isdigit():
                user_input += event.unicode
            elif event.key == pygame.K_r and game.game_over:
                game = Game()
                user_input = ""
                continue

    if not game.game_over:
        game.monster.update(dt)
        game.player.update(dt)
    
    monster_bar.max_health = game.monster.max_health
    
    screen.blit(background, (0, 0))

    # Dibujar paneles
    player_panel.draw(screen)
    monster_panel.draw(screen)

    game.monster.draw(screen, 500, 180)
    game.player.draw(screen, 60, 180)

    # Títulos
    player_title = font.render("Jugador", True, (255, 255, 255))
    monster_title = font.render("Monstruo", True, (255, 255, 255))

    screen.blit(player_title, (120, 50))
    screen.blit(monster_title, (540, 50))

    # Barras de vida
    player_bar.draw(screen, game.player.get_health())
    monster_bar.draw(screen, game.monster.health)

    # Pregunta
    question_text = f"{game.question.a} + {game.question.b}"
    question_surface = font.render(question_text, True, (255, 255, 255))
    screen.blit(question_surface, (350, 250))

    # Input
    input_surface = font.render(user_input, True, (0, 255, 255))
    screen.blit(input_surface, (350, 300))

    # Mensaje resultado
    message_display.draw(screen)

    # Contador
    counter_text = font.render(
        f"Derrotados: {game.monsters_defeated}/{game.max_monsters}",
        True,
        (255, 255, 0)
    )
    screen.blit(counter_text, (300, 500))

    if game.game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        if game.player.is_alive():
            end_text = big_font.render("GANASTE!", True, (0, 255, 0))
        else:
            end_text = big_font.render("GAME OVER", True, (255, 0, 0))

        restart_text = font.render("Presiona R para Reiniciar", True, (255, 255, 255))

        screen.blit(end_text, (WIDTH//2 - end_text.get_width()//2, 220))
        screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, 300))

    pygame.display.flip()

pygame.quit()
sys.exit()