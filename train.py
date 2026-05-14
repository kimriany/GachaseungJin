import pickle
from env import Env
from agent import Agent
from config import *

env = Env()
agent = Agent()

try:
    with open("qtable.pkl", "rb") as f:
        agent.q = pickle.load(f)

    print("불러오기 완료")

except:
    print("새로 학습 시작")

for episode in range(EPISODES):
    state = env.reset()

    total = 0

    while True:
        action = agent.act(state)

        next_state, reward, done = env.step(action)

        agent.learn(state, action, reward, next_state)

        state = next_state

        total += reward

        if done:
            break

    agent.decay()

    if episode % 100 == 0:
        print(episode, total, agent.epsilon)

with open("qtable.pkl", "wb") as f:
    pickle.dump(agent.q, f)

print("학습 완료")
print("저장 완료")