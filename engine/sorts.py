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