import random
import numpy as np

class MonteCarloAgent:

    def __init__(self):

        self.actions = [0,1,2,3]
        
        self.q_table = np.zeros((4,4,4))
        self.returns_count = np.zeros((4,4,4))

        self.gamma = 0.9 # Discount rate. Values future rewards a lot. 

    def choose_action(self, state, epsilon):

        if random.random() < epsilon:
            return random.choice(self.actions)
        
        return np.argmax(self.q_table[state])
        
    def learn_episode(self, episode):

        G = 0

        # Work backwards through the episode: 

        for state, action, reward in reversed(episode):

            G = reward + self.gamma * G

            row, col = state

            self.returns_count[row, col, action] += 1

            count = self.returns_count[row, col, action]

            old_q = self.q_table[row, col, action]

            # Incremental average of observed returns:

            self.q_table[row, col, action] = (old_q + (G - old_q) / count)

            
