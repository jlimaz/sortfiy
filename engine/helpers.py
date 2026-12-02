def make_step(array, action, pointers=None, comparisons=0, swaps=0, pivot=None, result=None):
    return {
        "array": list(array), # a copy, so later changes don't rewrite old steps
        "action": action,     # "compare", "swap", "found", "done", ...
        "pointers": pointers or {},
        "pivot": pivot or {},
        "comparisons": comparisons,
        "swaps": swaps,
        "result": result
    }

def merge(arr, low, mid, high, comparisons, swaps):
    i, j = low, mid
    merged = []
    while i < mid and j < high:
        comparisons += 1
        yield make_step(arr, "compare", pointers={"i": i, "j": j}, comparisons=comparisons, swaps=swaps)
        if arr[i] <= arr[j]:
            merged.append(arr[i])
            i += 1
        else:
            merged.append(arr[j])
            j += 1
    merged.extend(arr[i:mid])  # leftover from left (if any)
    merged.extend(arr[j:high])   # leftover from right (if any)

    for k in range(low, high):    # copy the merged block back into arr
        arr[k] = merged[k - low]
        yield make_step(arr, "write", pointers={"k": k}, comparisons=comparisons, swaps=swaps)

    return comparisons

def partition(arr, low, high, comparisons, swaps):
    pivot = arr[high]
    i = low  # everything left of i is < pivot

    for j in range(low, high):
        comparisons += 1
        yield make_step(arr, "compare", pointers={"i": i, "j": j}, comparisons=comparisons, swaps=swaps, pivot=high)
        if arr[j] < pivot:
            if i != j:  # skip pointless self-swaps
                arr[i], arr[j] = arr[j], arr[i]
                swaps += 1
                yield make_step(arr, "swap", pointers={"i": i, "j": j}, comparisons=comparisons, swaps=swaps, pivot=high)
            i += 1

    if i != high:  # move the pivot into its final spot
        arr[i], arr[high] = arr[high], arr[i]
        swaps += 1
        yield make_step(arr, "swap", pointers={"i": i, "j": high}, comparisons=comparisons, swaps=swaps, pivot=i)

    return i, comparisons, swaps