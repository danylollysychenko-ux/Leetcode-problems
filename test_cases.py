import unittest
from search_insert_position import SearchInsertPosition

class TestBinarySearchInsertion(unittest.TestCase):
    def test_target_in_middle(self):
        searcher = SearchInsertPosition([1, 3, 5, 6], 5)
        self.assertEqual(searcher.insert_position(), 2)
        print("Passed.")

    def test_target_in_first(self):
        searcher = SearchInsertPosition([1, 3, 5, 6], 1)
        self.assertEqual(searcher.insert_position(), 0)
        print("Passed.")

    def test_target_in_last(self):
        searcher = SearchInsertPosition([1, 3, 5, 6], 6)
        self.assertEqual(searcher.insert_position(), 3)
        print("Passed.")

    def test_target_in_second(self):
        searcher = SearchInsertPosition([1, 3, 5, 6], 3)
        self.assertEqual(searcher.insert_position(), 1)
        print("Passed.")

    def test_target_in_second_last(self):
        searcher = SearchInsertPosition([1, 3, 5, 6], 5)
        self.assertEqual(searcher.insert_position(), 2)
        print("Passed.")

if __name__ == "__main__":
    unittest.main(verbosity=2)  # verbosity=2 shows each test name