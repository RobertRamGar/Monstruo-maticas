import pygame

class HealthBar:
    def __init__(self, x, y, width, height, max_health):
        self.rect = pygame.Rect(x, y, width, height)
        self.max_health = max_health

    def draw(self, screen, current_health):
        ratio = current_health / self.max_health
        pygame.draw.rect(screen, (255, 0, 0), self.rect)
        pygame.draw.rect(screen, (0, 255, 0), (self.rect.x, self.rect.y, self.rect.width * ratio, self.rect.height))
        pygame.draw.rect(screen, (255, 255, 255), self.rect, 2)

class Panel:
    def __init__(self, x, y, width, height, color=(40, 40, 60)):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        pygame.draw.rect(screen, (255, 255, 255), self.rect, 2)

class MessageDisplay:
    def __init__(self, font):
        self.font = font
        self.message = ""
        self.timer = 0

    def show(self, message):
        self.message = message
        self.timer = 60

    def draw(self, screen):
        if self.timer > 0:
            color = (0, 255, 0) if self.message == "Correcto!" else (255, 0, 0)
            text = self.font.render(self.message, True, color)
            screen.blit(text, (340, 400))
            self.timer -= 1