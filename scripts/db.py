import sqlite3


DB_FILE = "game.db"




class DB_API:
	def __init__(self):
		self.db_file = DB_FILE
		

	def _init_connection(self):
		self.connection = sqlite3.connect(self.db_file)

	