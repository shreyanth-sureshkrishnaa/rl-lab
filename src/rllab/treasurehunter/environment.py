class TreasureEnvironment:

    def __init__(self):
        self.start = (0,0)
        self.goal = (3,3)

        self.walls = [(1,1), (2,1)]

        self.actions = {
            0: (-1, 0), # Up
            1: (1, 0), # Down
            2: (0, -1), # Left
            3: (0, 1), # Right
        }

        self.reset()


    def reset(self):

        self.agent_position = self.start
        return self.agent_position

    def step(self, action):

        # 1. Calculate the new position. 

        row, col = self.agent_position

        move = self.actions[action]

        new_position = (row + move[0], col + move[1])

        # 2. Check if the new position is valid.

        new_row, new_col = new_position

        valid = (
            0 <= new_row < 4 and
            0 <= new_col < 4 and
            new_position not in self.walls
        )

        # 3. If invalid, keep the old position. 

        if not valid:

            reward = -2

            self.agent_position = (row, col)

        # 4. Otherwise, update agent position. 

        elif new_position == self.goal:
            reward = 10
            self.agent_position = new_position

        else:
            reward = -1
            self.agent_position = new_position

        # 7. Check whether the episode is finished. 

        done = self.agent_position == self.goal

        # 8. Return state, reward, done. 

        return self.agent_position, reward, done
