import pygame
import pickle
from env import Env
from agent import Agent
from config import *

pygame.init()

screen = pygame.display.set_mode((W, H))
clock = pygame.time.Clock()

env = Env()
agent = Agent()

with open("qtable.pkl", "rb") as f:
    agent.q = pickle.load(f)

state = env.reset()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    action = agent.act(state)

    next_state, reward, done = env.step(action)

    state = next_state

    if done:
        state = env.reset()

    screen.fill((20, 20, 20))

    pygame.draw.rect(
        screen,
        (0, 200, 255),
        (
            env.player_x,
            env.player_y,
            env.player_w,
            env.player_h
        )
    )

    for enemy in env.enemies:
        pygame.draw.rect(
            screen,
            (255, 70, 70),
            (
                enemy[0],
                enemy[1],
                env.enemy_w,
                env.enemy_h
            )
        )

    pygame.display.update()

    clock.tick(60)