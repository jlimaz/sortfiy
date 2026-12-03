from engine.helpers import make_step, merge, partition


def start_step(arr):
    return make_step(arr, "start", message=f"{len(arr)} values, unsorted.")

def done_step(arr, comparisons, swaps):
    return make_step(arr, "done", comparisons=comparisons, swaps=swaps,
                     sorted_indices=range(len(arr)), message="Sorted.")

def bubble_sort(array):
    arr = list(array)
    n = len(arr)
    comparisons = 0
    swaps = 0
    done = set()  # indices already in their final place
    yield start_step(arr)

    for i in range(n - 1):
        swapped = False
        for j in range (n - 1 - i):
            comparisons += 1
            pointers = {"j": j, "j+1": j + 1}
            yield make_step(arr, "compare", pointers=pointers, comparisons=comparisons, swaps=swaps,
                            highlight=[j, j + 1], sorted_indices=done, message=f"Compare {arr[j]} and {arr[j + 1]}.")
            if arr[j] > arr [j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                yield make_step(arr, "swap", pointers=pointers, comparisons=comparisons, swaps=swaps,
                                highlight=[j, j + 1], sorted_indices=done, message=f"Swap {arr[j + 1]} and {arr[j]}.")
                swapped = True
        done.add(n - 1 - i)  # each pass carries the largest remaining value to the end
        if not swapped: # nothing moved, so it's already sorted
            break
    yield done_step(arr, comparisons, swaps)

def selection_sort(array):
    arr = list(array)
    n = len(arr)
    comparisons = 0
    swaps = 0
    done = set()
    yield start_step(arr)

    for i in range(n - 1):
        currMin = i

        for j in range(i + 1, n):
            comparisons += 1
            smaller = arr[j] < arr[currMin]
            message = f"{arr[j]} < {arr[currMin]}. New minimum." if smaller else f"Compare {arr[j]} with minimum {arr[currMin]}."
            yield make_step(arr, "compare", pointers={"i": i, "j": j, "min": currMin}, comparisons=comparisons, swaps=swaps,
                            pivot=currMin, highlight=[j], sorted_indices=done, message=message)
            if smaller:
                currMin = j

        if currMin != i:
            swaps += 1
            arr[currMin], arr[i] = arr[i], arr[currMin]
            yield make_step(arr, "swap", pointers={"i": i, "min": currMin}, comparisons=comparisons, swaps=swaps,
                            highlight=[i, currMin], sorted_indices=done, message=f"Move {arr[i]} to index {i}.")
        done.add(i)

    yield done_step(arr, comparisons, swaps)

def insertion_sort(array):
    arr = list(array)
    comparisons = 0
    swaps = 0
    yield start_step(arr)

    for i in range (1, len(arr)):
        j = i
        while j > 0:
            comparisons += 1
            yield make_step(arr, "compare", pointers={"i": i, "j": j}, comparisons=comparisons, swaps=swaps,
                            pivot=j, highlight=[j - 1], active_range=(0, i), message=f"Compare {arr[j]} with {arr[j - 1]}.")

            if arr[j - 1] <= arr[j]:
                break

            arr[j - 1], arr [j] = arr[j], arr[j - 1]
            swaps += 1
            j -= 1
            yield make_step(arr, "swap", pointers={"i": i, "j": j}, comparisons=comparisons, swaps=swaps,
                            pivot=j, highlight=[j + 1], active_range=(0, i), message=f"Shift {arr[j + 1]} right.")

    yield done_step(arr, comparisons, swaps)

def merge_sort(array):
    arr = list(array)
    n = len(arr)
    comparisons = 0
    swaps = 0
    yield start_step(arr)

    width = 1
    while width < n:
        for lo in range(0, n, 2 * width):
            mid = min(lo + width, n)
            hi = min(lo + 2 * width, n)
            if mid >= hi:  # no right half to merge with
                continue
            comparisons, swaps = yield from merge(arr, lo, mid, hi, comparisons, swaps)
        width *= 2

    yield done_step(arr, comparisons, swaps)

def quick_sort(array):
    arr = list(array)
    n = len(arr)
    comparisons = 0
    swaps = 0
    done = set()
    yield start_step(arr)

    stack = [(0, n - 1)]  # ranges still to sort
    while stack:
        low, high = stack.pop()
        if low > high:
            continue
        if low == high:  # 1 element: already in its final place
            done.add(low)
            continue
        p, comparisons, swaps = yield from partition(arr, low, high, comparisons, swaps, done)
        done.add(p)
        stack.append((p + 1, high))  # right side
        stack.append((low, p - 1))  # left side (pushed last, so it runs first)

    yield done_step(arr, comparisons, swaps)
