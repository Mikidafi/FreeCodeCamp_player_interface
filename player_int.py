import random
from abc import ABC, abstractmethod


class Player(ABC):
    """docstring for Player"""
    def __init__(self):
        super(Player, self).__init__()
        self.moves = []
        self.position = (0, 0)
        self.path = [self.position]
        self.level = 1

    def make_move(self):
        old_x, old_y = self.position
        x,y = random.choice(self.moves)
        self.position = (old_x + x,old_y + y)
        self.path.append(self.position)
        return self.position
        
    @abstractmethod
    def level_up(self):
        pass

class Pawn(Player):
    """docstring for Pawn"""
    def __init__(self):
        super().__init__()
        self.moves = [(0,1), (1,0), (0, -1), (-1, 0)]

    def level_up(self):
        self.level += 1
        self.moves.extend([(1, 1), (1, -1), (-1, 1), (-1, -1)])
        
    

class Knight(Player):
	"""docstring for Knight"""
	def __init__(self):
		super().__init__()
		self.moves = [(2,1), (2,-1), (-2,1), (-2,-1), (1,2), (1,-2), (-1,2), (-1,-2)]
		
		
		



		