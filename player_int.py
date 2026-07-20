from abc import ABC

class Player(ABC):
	"""docstring for Player"""
	def __init__(self):
		super(Player, self).__init__()
		self.moves = []
		self.position = (0,0)
		self.path = [self.position]

	def make_move(self):
		pass

		