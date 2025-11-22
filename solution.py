from abc import ABC, abstractmethod

class Algorithm(ABC):
    def __init__(self, role):
        self.role = role
        
    @abstractmethod
    def next_move(self, cur_state):
        pass