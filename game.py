from player import Player
from monster import FireMonster, MonsterFactory
from question import MathQuestion

class Game:
    def __init__(self):
        self.player = Player()
        self.monster = MonsterFactory.create_monster()
        self.monsters_defeated = 0
        self.max_monsters = 5
        self.question = MathQuestion()
        self.game_over = False

    def process_answer(self, user_input):
        if self.question.check_answer(user_input):
            self.monster.take_damage(self.player.attack())
            result = "correct"
        else:
            self.player.take_damage(self.monster.attack())
            result = "wrong"

        if not self.monster.is_alive():
            self.monsters_defeated += 1
            if self.monsters_defeated >= self.max_monsters:
                self.game_over = True
            else:
                self.monster = MonsterFactory.create_monster()

        self.question.generate()

        if not self.player.is_alive():
            self.game_over = True

        return result