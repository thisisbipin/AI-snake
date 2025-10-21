import random

from constants import GRID_HEIGHT, GRID_WIDTH


class Food:
    def __init__(self, snake):
        self.position = self.generate_position(snake)

    def generate_position(self, snake):
        if len(snake.body) >= GRID_WIDTH * GRID_HEIGHT:
            return None  # No space left for food
        # we can make a List[(x,y)] and then remove the body of snake from that
        # to make it more efficient, but will do it later
        while True:
            pos = (
                random.randint(0, GRID_WIDTH - 1),
                random.randint(0, GRID_HEIGHT - 1),
            )
            if pos not in snake.body:
                return pos

    def respawn(self, snake):
        self.position = self.generate_position(snake)
