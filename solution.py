from abc import ABC, abstractmethod

class Algorithm(ABC):
    def __init__(self, role):
        self.role = role        # "black" / "white"    "white" moves first

    def get_valid_moves(self, cur_state):
        return cur_state.get_legal_moves()

    @abstractmethod
    def next_move(self, cur_state):
        pass