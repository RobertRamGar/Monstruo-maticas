import random
class MathQuestion:
    def __init__(self):
        self.generate()

    def generate(self):
        self.a = random.randint(1, 99)
        self.b = random.randint(1, 99)
        self.answer = self.a + self.b

    def check_answer(self, user_input):
        try:
            return int(user_input) == self.answer
        except ValueError:
            return False