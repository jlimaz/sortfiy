from engine.helpers import make_step

def binary_search(array, target):
    low = 0
    high = len(array) - 1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        yield make_step(array, "compare", pointers={"low": low, "mid": mid, "high": high}, comparisons=comparisons)

        if array[mid] == target:
            yield make_step(array, "found", pointers={"mid": mid}, comparisons=comparisons, result=mid)
            return
        elif array[mid] < target:
            low = mid + 1
        else:
            high = mid + 1

    yield make_step(array, "not_found", comparisons=comparisons, result=-1)

def linear_search(array, target):
    comparisons = 0

    for i in range(len(array)):
        comparisons += 1
        yield make_step(array, "compare", pointers={"pointer": i}, comparisons=comparisons)
        if array[i] == target:
            yield make_step(array, "found", pointers={"pointer": i}, comparisons=comparisons, result=i)
            return
    yield make_step(array, "not_found", comparisons=comparisons, result=-1) 