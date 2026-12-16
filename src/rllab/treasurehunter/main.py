from environment import TreasureEnvironment
from agent import Agent

env = TreasureEnvironment()
agent = Agent()

state = env.reset()

done = False

for episode in range(10):

    state = env.reset()
    done = False
    total_reward = 0
    steps = 0

    while not done and steps < 100:

        action = agent.choose_action()

        next_state, reward, done = env.step(action)

        total_reward += reward
        steps += 1

        state = next_state

    print(
        f"Episode: {episode + 1}, "
        f"Steps: {steps}, "
        f"Total Reward: {total_reward}"
    )