from abc import ABC, abstractmethod

class Algorithm(ABC):
    def __init__(self, role):
        self.role = role        # "black" / "white"    "white" moves first

    def valid_moves(self, cur_state):
        pass

    @abstractmethod
    def next_move(self, cur_state):
        pass