import random, unittest
from engine.sorts import bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort
from engine.search import linear_search, binary_search

class TestLinearSearch(unittest.TestCase):
    def check(self, data, target):
        steps = list(linear_search(data, target))  # list() runs the generator to the end
        expected = data.index(target) if target in data else -1
        self.assertEqual(steps[-1]["result"], expected)

    def test_random(self):
        data = [random.randint(0, 50) for _ in range(30)]
        self.check(data, random.choice(data))  # a target that's in the list
        self.check(data, 51)                   # a target that isn't

    def test_edge_cases(self):
        for data, target in (([], 1), ([1], 1), ([2, 2, 2], 2), ([5, 4, 3, 2, 1], 1)):
            with self.subTest(data=data, target=target):
                self.check(data, target)

class TestBinarySearch(unittest.TestCase):
    def check(self, data, target):
        data = sorted(data)  # binary search needs sorted input
        steps = list(binary_search(data, target))  # list() runs the generator to the end
        result = steps[-1]["result"]
        if target in data:
            self.assertEqual(data[result], target)  # any matching index is fine
        else:
            self.assertEqual(result, -1)

    def test_random(self):
        data = [random.randint(0, 50) for _ in range(30)]
        self.check(data, random.choice(data))  # a target that's in the list
        self.check(data, 51)                   # a target that isn't

    def test_edge_cases(self):
        for data, target in (([], 1), ([1], 1), ([2, 2, 2], 2), ([5, 4, 3, 2, 1], 1)):
            with self.subTest(data=data, target=target):
                self.check(data, target)

class TestBubbleSort(unittest.TestCase):
    def check(self, data):
        steps = list(bubble_sort(data))  # list() runs the generator to the end
        self.assertEqual(steps[-1]["array"], sorted(data))
        self.assertIsNone(steps[-1]["result"])  # sorts have no result

    def test_random(self):
        self.check([random.randint(0, 50) for _ in range(30)])

    def test_edge_cases(self):
        for data in ([], [1], [2, 2, 2], [5, 4, 3, 2, 1]):
            with self.subTest(data=data):
                self.check(data)

class TestSelectionSort(unittest.TestCase):
    def check(self, data):
        steps = list(selection_sort(data))  # list() runs the generator to the end
        self.assertEqual(steps[-1]["array"], sorted(data))
        self.assertIsNone(steps[-1]["result"])  # sorts have no result

    def test_random(self):
        self.check([random.randint(0, 50) for _ in range(30)])

    def test_edge_cases(self):
        for data in ([], [1], [2, 2, 2], [5, 4, 3, 2, 1]):
            with self.subTest(data=data):
                self.check(data)

class TestInsertionSort(unittest.TestCase):
    def check(self, data):
        steps = list(insertion_sort(data))  # list() runs the generator to the end
        self.assertEqual(steps[-1]["array"], sorted(data))
        self.assertIsNone(steps[-1]["result"])  # sorts have no result

    def test_random(self):
        self.check([random.randint(0, 50) for _ in range(30)])

    def test_edge_cases(self):
        for data in ([], [1], [2, 2, 2], [5, 4, 3, 2, 1]):
            with self.subTest(data=data):
                self.check(data)

class TestMergeSort(unittest.TestCase):
    def check(self, data):
        steps = list(merge_sort(data))  # list() runs the generator to the end
        self.assertEqual(steps[-1]["array"], sorted(data))
        self.assertIsNone(steps[-1]["result"])  # sorts have no result

    def test_random(self):
        self.check([random.randint(0, 50) for _ in range(30)])

    def test_edge_cases(self):
        for data in ([], [1], [2, 2, 2], [5, 4, 3, 2, 1]):
            with self.subTest(data=data):
                self.check(data)

class TestQuickSort(unittest.TestCase):
    def check(self, data):
        steps = list(quick_sort(data))  # list() runs the generator to the end
        self.assertEqual(steps[-1]["array"], sorted(data))
        self.assertIsNone(steps[-1]["result"])  # sorts have no result

    def test_random(self):
        self.check([random.randint(0, 50) for _ in range(30)])

    def test_edge_cases(self):
        for data in ([], [1], [2, 2, 2], [5, 4, 3, 2, 1]):
            with self.subTest(data=data):
                self.check(data)
