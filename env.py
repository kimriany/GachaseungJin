import random
from config import *

class Env:
    def __init__(self):
        self.reset()

    def reset(self):
        self.player_w = 35
        self.player_h = 35

        self.enemy_w = 35
        self.enemy_h = 35

        self.player_x = W // 2
        self.player_y = 520

        self.enemies = []

        for _ in range(3):
            self.enemies.append([
                random.randint(50, 750),
                random.randint(-600, -50)
            ])

        self.done = False

        return self.get_state()

    def get_nearest(self):
        nearest = self.enemies[0]

        for e in self.enemies:
            if e[1] > nearest[1]:
                nearest = e

        return nearest

    def get_state(self):
        enemy = self.get_nearest()

        dx = enemy[0] - self.player_x
        dy = enemy[1] - self.player_y

        if dx < -50:
            dx = -1
        elif dx > 50:
            dx = 1
        else:
            dx = 0

        if dy < -250:
            dy = -1
        elif dy > -120:
            dy = 1
        else:
            dy = 0

        return (dx, dy)

    def step(self, action):
        reward = 0.1

        if action == 0:
            self.player_x -= PLAYER_SPEED

        elif action == 1:
            self.player_x += PLAYER_SPEED

        self.player_x = max(
            0,
            min(W - self.player_w, self.player_x)
        )

        for enemy in self.enemies:
            enemy[1] += ENEMY_SPEED

            if enemy[1] > H:
                reward += 5

                enemy[0] = random.randint(50, 750)
                enemy[1] = random.randint(-300, -50)

            if (
                self.player_x < enemy[0] + self.enemy_w and
                self.player_x + self.player_w > enemy[0] and
                self.player_y < enemy[1] + self.enemy_h and
                self.player_y + self.player_h > enemy[1]
            ):
                reward = -20
                self.done = True

        if self.player_x <= 0 or self.player_x >= W - self.player_w:
            reward -= 1

        return self.get_state(), reward, self.done