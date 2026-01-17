import unittest
from src.library import Library

class TestLibrary(unittest.TestCase):

    def setUp(self):
        self.library = Library()
        self.library.add_book("B1", "Clean Code", "Robert Martin")

    def test_generate_report_contains_header(self):
        report = self.library.generate_report()
        self.assertIn("Book ID", report)

    def test_generate_report_contains_book(self):
        report = self.library.generate_report()
        self.assertIn("Clean Code", report)

if __name__ == "__main__":
    unittest.main()

