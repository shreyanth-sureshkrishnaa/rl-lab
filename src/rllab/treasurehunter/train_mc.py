import numpy as np
from environment import TreasureEnvironment
from mc_agent import MonteCarloAgent

env = TreasureEnvironment()
agent = MonteCarloAgent()

episodes = 100
epsilon = 0.2
episode_rewards = []

for episode_num in range(episodes):

    state = env.reset()
    done = False

    total_reward = 0
    steps = 0

    # Store the entire episode:

    episode_data = []

    while not done and steps < 100:

        action = agent.choose_action(state, epsilon)
        next_state, reward, done = env.step(action)

        # Record (state, action, reward)

        episode_data.append((state, action, reward))

        state = next_state
        total_reward += reward
        steps += 1

    agent.learn_episode(episode_data)

    if (episode_num + 1) % 2 == 0:
            print(
                f"Episode: {episode_num + 1}, "
                f"Reward: {total_reward}, "
                f"Steps: {steps}"
            )

    epsilon = max(0.01, epsilon * 0.995)
    episode_rewards.append(total_reward)

np.save("monte_carlo_rewards.npy", episode_rewards)
