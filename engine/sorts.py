from engine.trace import make_step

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