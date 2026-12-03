def make_step(array, action, pointers=None, comparisons=0, swaps=0, pivot=None, result=None,
              highlight=None, highlight_type=None, sorted_indices=None, active_range=None, found=None, message=""):
    return {
        "array": list(array), # a copy, so later changes don't rewrite old steps
        "action": action,     # "start", "compare", "swap", "write", "found" or "done"
        "pointers": pointers or {},
        "pivot": pivot,
        "comparisons": comparisons,
        "swaps": swaps,
        "result": result,
        # what the frontend needs to color the bars and write the status line
        "highlight": highlight or [],  # indices being compared or swapped right now
        "highlightType": highlight_type or ("swap" if action == "swap" else "compare"),
        "sorted": sorted(sorted_indices or []),  # indices already in their final place
        "range": list(active_range) if active_range else None,  # bars outside it are dimmed
        "found": found,
        "message": message,
    }

def merge(arr, low, mid, high, comparisons, swaps):
    i, j = low, mid
    span = (low, high - 1)
    merged = []
    while i < mid and j < high:
        comparisons += 1
        yield make_step(arr, "compare", pointers={"i": i, "j": j}, comparisons=comparisons, swaps=swaps,
                        highlight=[i, j], active_range=span, message=f"Compare {arr[i]} and {arr[j]}.")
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
        swaps += 1  # merge sort counts writes instead of swaps
        yield make_step(arr, "write", pointers={"k": k}, comparisons=comparisons, swaps=swaps,
                        highlight=[k], highlight_type="swap", active_range=span,
                        message=f"Merging {low}–{high - 1}. Write {arr[k]} to index {k}.")

    return comparisons, swaps

def partition(arr, low, high, comparisons, swaps, done):
    pivot = arr[high]
    span = (low, high)
    i = low  # everything left of i is < pivot

    for j in range(low, high):
        comparisons += 1
        less = arr[j] < pivot
        yield make_step(arr, "compare", pointers={"i": i, "j": j}, comparisons=comparisons, swaps=swaps, pivot=high,
                        highlight=[j], sorted_indices=done, active_range=span,
                        message=f"{arr[j]} {'<' if less else '≥'} pivot {pivot}.")
        if less:
            if i != j:  # skip pointless self-swaps
                arr[i], arr[j] = arr[j], arr[i]
                swaps += 1
                yield make_step(arr, "swap", pointers={"i": i, "j": j}, comparisons=comparisons, swaps=swaps, pivot=high,
                                highlight=[i, j], sorted_indices=done, active_range=span,
                                message=f"Swap {arr[i]} to the left side.")
            i += 1

    if i != high:  # move the pivot into its final spot
        arr[i], arr[high] = arr[high], arr[i]
        swaps += 1
        yield make_step(arr, "swap", pointers={"i": i}, comparisons=comparisons, swaps=swaps,
                        highlight=[i, high], sorted_indices=done, active_range=span,
                        message=f"Pivot {pivot} lands at index {i}.")

    return i, comparisons, swaps
