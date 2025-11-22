from solution import Algorithm
import random

class randomMove(Algorithm):
    def __init__(self, role):
        super().__init__(role)

    def next_move(self, cur_state):
        legal_moves = cur_state.get_legal_moves()
        if not legal_moves:
            return None
        return random.choice(legal_moves)