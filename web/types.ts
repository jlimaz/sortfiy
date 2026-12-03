export type AlgoKey = "linear" | "binary" | "bubble" | "selection" | "insertion" | "merge" | "quick";

export type Order = "random" | "nearly" | "reversed" | "sorted";

export type Step = {
  array: number[];
  action: "start" | "compare" | "swap" | "write" | "found" | "done";
  pointers: Record<string, number>;
  pivot: number | null;
  comparisons: number;
  swaps: number;
  result: number | null;
  highlight: number[];
  highlightType: "compare" | "swap";
  sorted: number[];
  range: [number, number] | null;
  found: number | null;
  message: string;
};
