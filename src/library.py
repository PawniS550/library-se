class Library :
	def __init__(self):
		self.books = {} #empty db
	
	def add_book(self, book_id, title, author):
		if book_id in self.books:
			raise ValueError("Book ID Already Exists !")
		
		self.books[book_id] = { "title" : title, "author" : author, "status" : "available" }
		
		
