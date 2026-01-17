import unittest 
from src.library import Library

class TestLibrarySprint1(unittest.TestCase):
	
	def setUp(self):
		self.library = Library()
	
	def test_add_books(self):
		self.library.add_book("01","Sommerville","Addison-Wesley")
		self.assertIn("01",self.library.books)
	
	def test_add_duplicate_book(self):
		self.library.add_book("01","Sommerville","Addison-Wesley")
		with self.assertRaises(ValueError):
			self.library.add_book("01","Sommerville","Addison-Wesley")

if __name__ == "__main__":
	unittest.main()
