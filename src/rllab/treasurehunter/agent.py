import random
import numpy

class Agent: 

    def __init__(self):

        self.actions = [0,1,2,3]

        self.q_table = np.zeros((4, 4, 4)) # 4 actions per state, 16 possible states.

    def choose_action(self):

        row, col = state

        return np.argmax(self.q_table[row, col])

        
    

