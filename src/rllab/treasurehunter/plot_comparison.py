
import numpy as np
import matplotlib.pyplot as plt

# Load training results
q_rewards = np.load("q_learning_rewards.npy")
mc_rewards = np.load("monte_carlo_rewards.npy")


def moving_average(data, window=50):
    return np.convolve(
        data,
        np.ones(window) / window,
        mode="valid"
    )


# Smooth the rewards
q_smooth = moving_average(q_rewards)
mc_smooth = moving_average(mc_rewards)

# Plot
plt.figure(figsize=(12, 6))

plt.plot(
    range(len(q_smooth)),
    q_smooth,
    label="Q-learning",
    linewidth=2
)

plt.plot(
    range(len(mc_smooth)),
    mc_smooth,
    label="Monte Carlo",
    linewidth=2
)

plt.xlabel("Episode")
plt.ylabel("Average Reward (50-episode window)")
plt.title("Monte Carlo vs Q-learning")

plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("comparison.png", dpi=150, bbox_inches="tight")
print("Graph saved to comparison.png")
