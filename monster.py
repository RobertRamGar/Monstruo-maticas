import random
import pygame

def load_flipped(path):
    image = pygame.image.load(path).convert_alpha()
    image = pygame.transform.flip(image, True, False)
    image = pygame.transform.scale(image, (250, 250))
    return image  

class Monster:
    def __init__(self, health):
        self.max_health = health
        self.health = health

        self.current_frames = []
        self.frame_index = 0
        self.animation_speed = 0.04
        self.animation_timer = 0

        self.state = "idle"

    def attack(self):
        self.state = "attack"
        self.frame_index = 0
        return self.get_damage()
    
    def get_damage(self):
        raise NotImplementedError("Subclasses must implement get_damage()")
    
    def take_damage(self, amount):
        self.health -= amount
        if self.health < 0:
            self.health = 0

        self.state = "hurt"
        self.frame_index = 0
        self.current_frames = self.hurt_frames
    
    def is_alive(self):
        return self.health > 0
    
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

    
class FireMonster(Monster):
    def __init__(self):
        super().__init__(80)

        self.idle_frames = [
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_000.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_001.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_002.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_003.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_004.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_005.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_006.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_007.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_008.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_009.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_010.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_011.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_012.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_013.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_014.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_015.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_016.png"),
            load_flipped("assets/fire_golem/idle/0_Golem_Idle_017.png")
        ]

        self.hurt_frames = [
            load_flipped("assets/fire_golem/hurt/0_Golem_Hurt_000.png"),
            load_flipped("assets/fire_golem/hurt/0_Golem_Hurt_001.png"),
            load_flipped("assets/fire_golem/hurt/0_Golem_Hurt_002.png"),
            load_flipped("assets/fire_golem/hurt/0_Golem_Hurt_003.png"),
            load_flipped("assets/fire_golem/hurt/0_Golem_Hurt_004.png"),
            load_flipped("assets/fire_golem/hurt/0_Golem_Hurt_005.png"),
            load_flipped("assets/fire_golem/hurt/0_Golem_Hurt_006.png"),
            load_flipped("assets/fire_golem/hurt/0_Golem_Hurt_007.png"),
            load_flipped("assets/fire_golem/hurt/0_Golem_Hurt_008.png"),
            load_flipped("assets/fire_golem/hurt/0_Golem_Hurt_009.png"),
            load_flipped("assets/fire_golem/hurt/0_Golem_Hurt_010.png"),
            load_flipped("assets/fire_golem/hurt/0_Golem_Hurt_011.png")
        ]

        self.attack_frames = [
            load_flipped("assets/fire_golem/attack/0_Golem_Slashing_000.png"),
            load_flipped("assets/fire_golem/attack/0_Golem_Slashing_001.png"),
            load_flipped("assets/fire_golem/attack/0_Golem_Slashing_002.png"),
            load_flipped("assets/fire_golem/attack/0_Golem_Slashing_003.png"),
            load_flipped("assets/fire_golem/attack/0_Golem_Slashing_004.png"),
            load_flipped("assets/fire_golem/attack/0_Golem_Slashing_005.png"),
            load_flipped("assets/fire_golem/attack/0_Golem_Slashing_006.png"),
            load_flipped("assets/fire_golem/attack/0_Golem_Slashing_007.png"),
            load_flipped("assets/fire_golem/attack/0_Golem_Slashing_008.png"),
            load_flipped("assets/fire_golem/attack/0_Golem_Slashing_009.png"),
            load_flipped("assets/fire_golem/attack/0_Golem_Slashing_010.png"),
            load_flipped("assets/fire_golem/attack/0_Golem_Slashing_011.png")
        ]

        self.current_frames = self.idle_frames

    def get_damage(self):
        self.current_frames = self.attack_frames
        return 15
    
class IceMonster(Monster):
    def __init__(self):
        super().__init__(100)

        self.idle_frames = [
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_000.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_001.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_002.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_003.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_004.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_005.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_006.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_007.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_008.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_009.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_010.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_011.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_012.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_013.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_014.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_015.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_016.png"),
            load_flipped("assets/ice_golem/idle/0_Golem_Idle_017.png")
        ]

        self.hurt_frames = [
            load_flipped("assets/ice_golem/hurt/0_Golem_Hurt_000.png"),
            load_flipped("assets/ice_golem/hurt/0_Golem_Hurt_001.png"),
            load_flipped("assets/ice_golem/hurt/0_Golem_Hurt_002.png"),
            load_flipped("assets/ice_golem/hurt/0_Golem_Hurt_003.png"),
            load_flipped("assets/ice_golem/hurt/0_Golem_Hurt_004.png"),
            load_flipped("assets/ice_golem/hurt/0_Golem_Hurt_005.png"),
            load_flipped("assets/ice_golem/hurt/0_Golem_Hurt_006.png"),
            load_flipped("assets/ice_golem/hurt/0_Golem_Hurt_007.png"),
            load_flipped("assets/ice_golem/hurt/0_Golem_Hurt_008.png"),
            load_flipped("assets/ice_golem/hurt/0_Golem_Hurt_009.png"),
            load_flipped("assets/ice_golem/hurt/0_Golem_Hurt_010.png"),
            load_flipped("assets/ice_golem/hurt/0_Golem_Hurt_011.png")
        ]

        self.attack_frames = [
            load_flipped("assets/ice_golem/attack/0_Golem_Slashing_000.png"),
            load_flipped("assets/ice_golem/attack/0_Golem_Slashing_001.png"),
            load_flipped("assets/ice_golem/attack/0_Golem_Slashing_002.png"),
            load_flipped("assets/ice_golem/attack/0_Golem_Slashing_003.png"),
            load_flipped("assets/ice_golem/attack/0_Golem_Slashing_004.png"),
            load_flipped("assets/ice_golem/attack/0_Golem_Slashing_005.png"),
            load_flipped("assets/ice_golem/attack/0_Golem_Slashing_006.png"),
            load_flipped("assets/ice_golem/attack/0_Golem_Slashing_007.png"),
            load_flipped("assets/ice_golem/attack/0_Golem_Slashing_008.png"),
            load_flipped("assets/ice_golem/attack/0_Golem_Slashing_009.png"),
            load_flipped("assets/ice_golem/attack/0_Golem_Slashing_010.png"),
            load_flipped("assets/ice_golem/attack/0_Golem_Slashing_011.png")
        ]

        self.current_frames = self.idle_frames

    def get_damage(self):
        self.current_frames = self.attack_frames
        return 10
    
class EarthMonster(Monster):
    def __init__(self):
        super().__init__(60)

        self.idle_frames = [
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_000.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_001.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_002.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_003.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_004.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_005.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_006.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_007.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_008.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_009.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_010.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_011.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_012.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_013.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_014.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_015.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_016.png"),
            load_flipped("assets/earth_golem/idle/0_Golem_Idle_017.png")
        ]

        self.hurt_frames = [
            load_flipped("assets/earth_golem/hurt/0_Golem_Hurt_000.png"),
            load_flipped("assets/earth_golem/hurt/0_Golem_Hurt_001.png"),
            load_flipped("assets/earth_golem/hurt/0_Golem_Hurt_002.png"),
            load_flipped("assets/earth_golem/hurt/0_Golem_Hurt_003.png"),
            load_flipped("assets/earth_golem/hurt/0_Golem_Hurt_004.png"),
            load_flipped("assets/earth_golem/hurt/0_Golem_Hurt_005.png"),
            load_flipped("assets/earth_golem/hurt/0_Golem_Hurt_006.png"),
            load_flipped("assets/earth_golem/hurt/0_Golem_Hurt_007.png"),
            load_flipped("assets/earth_golem/hurt/0_Golem_Hurt_008.png"),
            load_flipped("assets/earth_golem/hurt/0_Golem_Hurt_009.png"),
            load_flipped("assets/earth_golem/hurt/0_Golem_Hurt_010.png"),
            load_flipped("assets/earth_golem/hurt/0_Golem_Hurt_011.png")
        ]

        self.attack_frames = [
            load_flipped("assets/earth_golem/attack/0_Golem_Slashing_000.png"),
            load_flipped("assets/earth_golem/attack/0_Golem_Slashing_001.png"),
            load_flipped("assets/earth_golem/attack/0_Golem_Slashing_002.png"),
            load_flipped("assets/earth_golem/attack/0_Golem_Slashing_003.png"),
            load_flipped("assets/earth_golem/attack/0_Golem_Slashing_004.png"),
            load_flipped("assets/earth_golem/attack/0_Golem_Slashing_005.png"),
            load_flipped("assets/earth_golem/attack/0_Golem_Slashing_006.png"),
            load_flipped("assets/earth_golem/attack/0_Golem_Slashing_007.png"),
            load_flipped("assets/earth_golem/attack/0_Golem_Slashing_008.png"),
            load_flipped("assets/earth_golem/attack/0_Golem_Slashing_009.png"),
            load_flipped("assets/earth_golem/attack/0_Golem_Slashing_010.png"),
            load_flipped("assets/earth_golem/attack/0_Golem_Slashing_011.png")
        ]

        self.current_frames = self.idle_frames

    def get_damage(self):
        self.current_frames = self.attack_frames
        return 20
    
class MonsterFactory:
    last_monster_type = None
    @staticmethod
    def create_monster():
        monsters = [FireMonster, IceMonster, EarthMonster]

        available = [
            m for m in monsters
            if m != MonsterFactory.last_monster_type
        ]
        choice = random.choice(available)
        MonsterFactory.last_monster_type = choice
        return choice()