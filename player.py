import pygame

def load_flipped(path):
    image = pygame.image.load(path).convert_alpha()
    image = pygame.transform.scale(image, (250, 250))
    return image  

class Player:
    def __init__(self, health=100):
        self.__health = health
        self.score = 0

        self.idle_frames = [
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_000.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_001.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_002.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_003.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_004.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_005.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_006.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_007.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_008.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_009.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_010.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_011.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_012.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_013.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_014.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_015.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_016.png"),
            load_flipped("assets/player/idle/0_Forest_Ranger_Idle_017.png")
        ]

        self.hurt_frames = [
            load_flipped("assets/player/hurt/0_Forest_Ranger_Hurt_000.png"),
            load_flipped("assets/player/hurt/0_Forest_Ranger_Hurt_001.png"),
            load_flipped("assets/player/hurt/0_Forest_Ranger_Hurt_002.png"),
            load_flipped("assets/player/hurt/0_Forest_Ranger_Hurt_003.png"),
            load_flipped("assets/player/hurt/0_Forest_Ranger_Hurt_004.png"),
            load_flipped("assets/player/hurt/0_Forest_Ranger_Hurt_005.png"),
            load_flipped("assets/player/hurt/0_Forest_Ranger_Hurt_006.png"),
            load_flipped("assets/player/hurt/0_Forest_Ranger_Hurt_007.png"),
            load_flipped("assets/player/hurt/0_Forest_Ranger_Hurt_008.png"),
            load_flipped("assets/player/hurt/0_Forest_Ranger_Hurt_009.png"),
            load_flipped("assets/player/hurt/0_Forest_Ranger_Hurt_010.png"),
            load_flipped("assets/player/hurt/0_Forest_Ranger_Hurt_011.png")
        ]

        self.attack_frames = [
            load_flipped("assets/player/attack/0_Forest_Ranger_Shooting_000.png"),
            load_flipped("assets/player/attack/0_Forest_Ranger_Shooting_001.png"),
            load_flipped("assets/player/attack/0_Forest_Ranger_Shooting_002.png"),
            load_flipped("assets/player/attack/0_Forest_Ranger_Shooting_003.png"),
            load_flipped("assets/player/attack/0_Forest_Ranger_Shooting_004.png"),
            load_flipped("assets/player/attack/0_Forest_Ranger_Shooting_005.png"),
            load_flipped("assets/player/attack/0_Forest_Ranger_Shooting_006.png"),
            load_flipped("assets/player/attack/0_Forest_Ranger_Shooting_007.png"),
            load_flipped("assets/player/attack/0_Forest_Ranger_Shooting_008.png")
        ]

        self.current_frames = self.idle_frames
        self.frame_index = 0
        self.animation_speed = 0.04
        self.animation_timer = 0

        self.state = "idle"

    def take_damage(self, amount):
        self.__health -= amount
        if self.__health < 0:
            self.__health = 0
        
        self.state = "hurt"
        self.frame_index = 0
        self.current_frames = self.hurt_frames

    def attack(self):
        self.state = "attack"
        self.frame_index = 0
        self.current_frames = self.attack_frames
        return 20
    
    def is_alive(self):
        return self.__health > 0
    
    def get_health(self):
        return self.__health
    
    def update(self, dt):
        if not self.current_frames:
            return

        self.animation_timer += dt
        if self.animation_timer >= self.animation_speed:
            self.animation_timer = 0
            self.frame_index += 1

            if self.frame_index >= len(self.current_frames):
                if self.state in ["attack", "hurt"]:
                    self.state = "idle"
                    self.current_frames = self.idle_frames
                self.frame_index = 0

    def draw(self, screen, x, y):
        if self.current_frames:
            sprite = self.current_frames[self.frame_index]
            screen.blit(sprite, (x, y))