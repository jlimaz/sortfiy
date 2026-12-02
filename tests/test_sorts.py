import random, unittest
from engine.sorts import bubble_sort

class TestBubbleSort(unittest.TestCase):
    def check(self, data):
        steps = list(bubble_sort(data))  # list() runs the generator to the end
        self.assertEqual(steps[-1]["result"], sorted(data))

    def test_random(self):
        self.check([random.randint(0, 50) for _ in range(30)])

    def test_edge_cases(self):
        for data in ([], [1], [2, 2, 2], [5, 4, 3, 2, 1]):
            with self.subTest(data=data):
                self.check(data)