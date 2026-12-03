from engine.helpers import make_step

def binary_search(array, target):
    array = sorted(array)  # binary search needs sorted input
    low = 0
    high = len(array) - 1
    comparisons = 0
    yield make_step(array, "start", pointers={"lo": low, "hi": high}, active_range=(low, high),
                    message=f"Looking for {target} in the sorted array.")

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        pointers = {"lo": low, "mid": mid, "hi": high}

        if array[mid] == target:
            yield make_step(array, "found", pointers=pointers, comparisons=comparisons, result=mid,
                            active_range=(low, high), found=mid, message=f"Found {target} at index {mid}.")
            return

        right = array[mid] < target
        yield make_step(array, "compare", pointers=pointers, comparisons=comparisons, highlight=[mid],
                        active_range=(low, high),
                        message=f"{array[mid]} {'<' if right else '>'} {target}. Keep the {'right' if right else 'left'} half.")
        if right:
            low = mid + 1
        else:
            high = mid - 1

    yield make_step(array, "done", comparisons=comparisons, result=-1, active_range=(low, low - 1),
                    message=f"Range is empty. {target} is not in the array.")

def linear_search(array, target):
    comparisons = 0
    yield make_step(array, "start", message=f"Looking for {target}.")

    for i in range(len(array)):
        comparisons += 1
        if array[i] == target:
            yield make_step(array, "found", pointers={"i": i}, comparisons=comparisons, result=i,
                            found=i, message=f"Found {target} at index {i}.")
            return
        yield make_step(array, "compare", pointers={"i": i}, comparisons=comparisons, highlight=[i],
                        message=f"{array[i]} is not {target}.")

    yield make_step(array, "done", comparisons=comparisons, result=-1, message=f"{target} is not in the array.")
