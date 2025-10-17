import random


class Food:
    def __init__(self, snake):
        self.position = self.generate_position(snake)

    def generate_position(self, snake):
        while True:
            pos = (
                random.randint(0, 29),
                random.randint(0, 29),
            )
            if pos not in snake.body:
                return pos

    def respawn(self, snake):
        self.position = self.generate_position(snake)
