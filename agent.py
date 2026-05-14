import random
from config import *

class Agent:
    def __init__(self):
        self.q = {}

        self.epsilon = EPSILON
        self.lr = LR
        self.gamma = GAMMA

    def get_q(self, state):
        if state not in self.q:
            self.q[state] = [0, 0, 0]

        return self.q[state]

    def act(self, state):
        if random.random() < self.epsilon:
            return random.randint(0, 2)

        q = self.get_q(state)
        return q.index(max(q))

    def learn(self, state, action, reward, next_state):
        q = self.get_q(state)
        next_q = self.get_q(next_state)

        q[action] += self.lr * (
            reward + self.gamma * max(next_q) - q[action]
        )

    def decay(self):
        if self.epsilon > EPSILON_MIN:
            self.epsilon *= EPSILON_DECAY