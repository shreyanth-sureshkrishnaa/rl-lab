import numpy as np
from environment import TreasureEnvironment
from agent import Agent

env = TreasureEnvironment()
agent = Agent()

episodes = 100
epsilon = 0.2
episode_rewards = []
for episode in range(episodes):

    state = env.reset()
    done = False

    total_reward = 0
    steps = 0

    while not done and steps < 100:

        # 1. Agent chooses an action: 

        action = agent.choose_action(state, epsilon)

        # 2. Environment executes it: 

        next_state, reward, done = env.step(action)

        # 3. Agent learns:

        agent.learn(state, action, reward, next_state, done)

        # 4. Update state

        state = next_state

        total_reward += reward
        steps += 1

    if (episode + 1) % 2 == 0:

        print(
            f"Episode: {episode + 1}, "
            f"Reward: {total_reward}, "
            f"Steps: {steps}"
        )

    epsilon = max(0.01, epsilon * 0.995)
    episode_rewards.append(total_reward)

np.save("q_learning_rewards.npy", episode_rewards)

print("\nQ-table:")

for row in range(4):
    for col in range(4):
        print(
            f"State ({row}, {col}):",
            agent.q_table[row, col]
        )