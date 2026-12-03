import type { AlgoKey } from "@/types";

type Algo = {
  name: string;
  kind: "search" | "sort";
  sub: string;
  cx: string;
  writes?: boolean;
};

export const ALGOS: Record<AlgoKey, Algo> = {
  linear: { name: "Linear search", kind: "search", cx: "O(n)",
    sub: "Check each value from left to right until the target turns up, or the end is reached without finding it." },
  binary: { name: "Binary search", kind: "search", cx: "O(log n)",
    sub: "Compare against the middle of a sorted range and discard the half that can't hold the target." },
  bubble: { name: "Bubble sort", kind: "sort", cx: "O(n²)",
    sub: "Swap neighbours that are out of order. Each pass carries the largest remaining value to the end." },
  selection: { name: "Selection sort", kind: "sort", cx: "O(n²)",
    sub: "Find the smallest remaining value and move it to the front of the unsorted part." },
  insertion: { name: "Insertion sort", kind: "sort", cx: "O(n²), best O(n)",
    sub: "Take the next value and shift it left, one swap at a time, until it sits in order with the values before it." },
  merge: { name: "Merge sort", kind: "sort", cx: "O(n log n)", writes: true,
    sub: "Split the array in halves, sort each half, then merge the two sorted runs back together, one write at a time." },
  quick: { name: "Quicksort", kind: "sort", cx: "O(n log n), worst O(n²)",
    sub: "Partition around a pivot, smaller values left and larger right, then recurse on each side." },
};
