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