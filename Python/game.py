import pygame
from algorithms.hamiltonian_cycle import get_grid_gradient
from constants import (
    BLACK,
    DOWN,
    GREEN,
    GRID_SIZE,
    GRID_WIDTH,
    LEFT,
    RED,
    RIGHT,
    UP,
    WHITE,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)
from food import Food
from snake import Snake


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.snake = Snake()
        self.food = Food(self.snake)
        self.score = 0
        self.game_over = False
        self.font = pygame.font.Font(None, 36)
        self.auto_mode = True
        self.grad = None
        self.won = False

    counter = 0

    def automated_move(self):
        if self.grad is None:
            self.grad = get_grid_gradient(GRID_WIDTH)
            print(self.grad)
        head_x, head_y = self.snake.body[0]
        if self.grad[head_y][head_x] != -1:
            self.snake.change_direction(self.grad[head_y][head_x])

    def handle_events(self):
        self.counter += 1
        if self.auto_mode:
            self.automated_move()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                if self.game_over:
                    if event.key == pygame.K_SPACE:
                        self.reset_game()
                else:
                    if event.key == pygame.K_UP:
                        self.snake.change_direction(UP)
                    elif event.key == pygame.K_DOWN:
                        self.snake.change_direction(DOWN)
                    elif event.key == pygame.K_LEFT:
                        self.snake.change_direction(LEFT)
                    elif event.key == pygame.K_RIGHT:
                        self.snake.change_direction(RIGHT)
                    elif event.key == pygame.K_a:
                        self.auto_mode = not self.auto_mode
        return True

    def reset_game(self):
        self.snake.reset()
        self.food = Food(self.snake)
        self.score = 0
        self.game_over = False

    def update(self):
        if not self.game_over:
            self.snake.move()

            if self.snake.check_collision():
                self.game_over = True

            if self.snake.body[0] == self.food.position:
                self.snake.eat()
                self.food.respawn(self.snake)
                if self.food.position is None:
                    self.food.position = (-1, -1)
                    self.won = True
                self.score += 10

    def draw(self):
        self.screen.fill(BLACK)

        # for x in range(0, WINDOW_WIDTH, GRID_SIZE):
        #     pygame.draw.line(self.screen, GRAY, (x, 0), (x, WINDOW_HEIGHT))
        # for y in range(0, WINDOW_HEIGHT, GRID_SIZE):
        #     pygame.draw.line(self.screen, GRAY, (0, y), (WINDOW_WIDTH, y))

        for i in range(len(self.snake.body)):
            prev_segment = self.snake.body[i - 1] if i > 0 else None
            segment = self.snake.body[i]
            next_segment = self.snake.body[i + 1] if i < len(self.snake.body) - 1 else None
            join = {
                "top": False,
                "bottom": False,
                "left": False,
                "right": False,
            }
            if prev_segment:
                delta = (prev_segment[0] - segment[0], prev_segment[1] - segment[1])
                join = {
                    "top": join["top"] or delta[1] == -1,
                    "bottom": join["bottom"] or delta[1] == 1,
                    "left": join["left"] or delta[0] == -1,
                    "right": join["right"] or delta[0] == 1,
                }
            else:
                join = {"top": False, "bottom": False, "left": False, "right": False}

            if next_segment:
                delta = (segment[0] - next_segment[0], segment[1] - next_segment[1])
                join = {
                    "top": join["top"] or delta[1] == 1,
                    "bottom": join["bottom"] or delta[1] == -1,
                    "left": join["left"] or delta[0] == 1,
                    "right": join["right"] or delta[0] == -1,
                }

            rect = pygame.Rect(segment[0] * GRID_SIZE, segment[1] * GRID_SIZE, GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(self.screen, GREEN, rect)
            top_left = rect.topleft
            top_right = rect.topright
            bottom_left = rect.bottomleft
            bottom_right = rect.bottomright

            w = 5

            if not join["top"]:
                pygame.draw.line(self.screen, BLACK, top_left, top_right, w)
            if not join["left"]:
                pygame.draw.line(self.screen, BLACK, top_left, bottom_left, w)
            if not join["right"]:
                pygame.draw.line(self.screen, BLACK, top_right, bottom_right, w)
            if not join["bottom"]:
                pygame.draw.line(self.screen, BLACK, bottom_left, bottom_right, w)

        food_rect = pygame.Rect(
            self.food.position[0] * GRID_SIZE,
            self.food.position[1] * GRID_SIZE,
            GRID_SIZE,
            GRID_SIZE,
        )
        pygame.draw.circle(self.screen, RED, food_rect.center, GRID_SIZE // 2)

        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))

        auto_mode_text = self.font.render(f"Auto Mode: {'On' if self.auto_mode else 'Off'}", True, WHITE)
        self.screen.blit(auto_mode_text, (10, 30))

        if self.game_over:
            game_over_text = self.font.render("GAME OVER", True, WHITE)
            restart_text = self.font.render("Press SPACE to restart", True, WHITE)
            text_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 20))
            restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 20))
            self.screen.blit(game_over_text, text_rect)
            self.screen.blit(restart_text, restart_rect)

        if self.won:
            win_text = self.font.render("YOU WIN!", True, WHITE)
            text_rect = win_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            self.screen.blit(win_text, text_rect)
        pygame.display.flip()

    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(40)

        pygame.quit()
