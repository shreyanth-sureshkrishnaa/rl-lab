import random
import numpy as np

class Agent: 

    def __init__(self):

        self.actions = [0,1,2,3]
        self.q_table = np.zeros((4, 4, 4)) # 4 actions per state, 16 possible states.

        self.alpha = 0.1
        self.gamma = 0.1

    def choose_action(self, state, epsilon):

        if random.random() < epsilon:
            return random.choice(self.actions)

        row, col = state

        return np.argmax(self.q_table[row, col]) # Returns the index of the maximum value in an array. So, naturally, 0,1,2,.. gets returned. 

    def learn(self, state, action, reward, next_state, done):

        row, col = state
        next_row, next_col = next_state
        
        current_q = self.q_table[row, col, action]

        if done:
            target = reward

        else:
            future_q = np.max(self.q_table[next_row, next_col])
            target = reward + self.gamma * future_q

        self.q_table[row, col, action] += self.alpha * (target - current_q)
    

