import random

from constants import GRID_HEIGHT, GRID_WIDTH


class Food:
    def __init__(self, snake):
        self.position = self.generate_position(snake)

    def generate_position(self, snake):
        while True:
            pos = (
                random.randint(0, GRID_WIDTH - 1),
                random.randint(0, GRID_HEIGHT - 1),
            )
            if pos not in snake.body:
                return pos

    def respawn(self, snake):
        self.position = self.generate_position(snake)
