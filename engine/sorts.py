from engine.helpers import make_step, merge, partition


def bubble_sort(array):
    arr = list(array)
    n = len(arr)
    comparisons = 0
    swaps = 0

    for i in range(n - 1):
        swapped = False
        for j in range (n - 1 - i):
            comparisons += 1
            yield make_step(arr, "compare", pointers={"i": j, "j": j + 1}, comparisons=comparisons, swaps=swaps)
            if arr[j] > arr [j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                yield make_step(arr, "swap", pointers={"i": j, "j": j + 1}, comparisons=comparisons, swaps=swaps)
                swapped = True
        if not swapped: # nothing moved, so it's already sorted
            break
    yield make_step(arr, "done", comparisons=comparisons, swaps=swaps, result=arr)

def selection_sort(array):
    arr = list(array)
    n = len(arr)
    comparisons = 0
    swaps = 0

    for i in range(n - 1):
        currMin = i

        for j in range(i + 1, n):
            comparisons += 1
            yield make_step(arr, "compare", pointers={"i": i, "j": j, "min": currMin}, comparisons=comparisons, swaps=swaps)
            if arr[j] < arr[currMin]:
                currMin = j
                yield make_step(arr, "new_min", pointers={"i": i, "min": currMin}, comparisons=comparisons, swaps=swaps)

        if currMin != i:
            swaps += 1
            arr[currMin], arr[i] = arr[i], arr[currMin]
            yield make_step(arr, "swap", pointers={"i": i, "j": currMin}, comparisons=comparisons, swaps=swaps)
    
    yield make_step(arr, "done", comparisons=comparisons, swaps=swaps, result=arr)

def insertion_sort(array):
    arr = list(array)
    comparisons = 0
    swaps = 0

    for i in range (1, len(arr)):
        j = i
        while j > 0:
            comparisons += 1
            yield make_step(arr, "compare", pointers={"i": i, "j": j}, comparisons=comparisons, swaps=swaps)
            
            if arr[j - 1] <= arr[j]:
                break

            arr[j - 1], arr [j] = arr[j], arr[j - 1]
            swaps += 1
            yield make_step(arr, "swap", pointers={"i": i, "j": j - 1}, comparisons=comparisons, swaps=swaps)
            j -= 1

    yield make_step(arr, "done", comparisons=comparisons, swaps=swaps, result=arr)

def merge_sort(array):
    arr = list(array)
    n = len(arr)
    comparisons = 0
    swaps = 0

    width = 1
    while width < n:
        for lo in range(0, n, 2 * width):
            mid = min(lo + width, n)
            hi = min(lo + 2 * width, n)
            if mid >= hi:  # no right half to merge with
                continue
            comparisons = yield from merge(arr, lo, mid, hi, comparisons, swaps)
        width *= 2

    yield make_step(arr, "done", comparisons=comparisons, swaps=swaps, result=arr)

def quick_sort(array):
    arr = list(array)
    n = len(arr)
    comparisons = 0
    swaps = 0

    stack = [(0, n - 1)]  # ranges still to sort
    while stack:
        low, high = stack.pop()
        if low >= high:  # 0 or 1 element: already sorted
            continue
        p, comparisons, swaps = yield from partition(arr, low, high, comparisons, swaps)
        stack.append((p + 1, high))  # right side
        stack.append((low, p - 1))  # left side (pushed last, so it runs first)

    yield make_step(arr, "done", comparisons=comparisons, swaps=swaps, result=arr)