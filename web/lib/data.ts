import type { Order } from "@/types";

// seeded RNG, used only for the first array so server and client render the same screen.
export function seededRandom(seed: number) {
  return () => {
    seed = (seed * 1664525 + 1013904223) >>> 0;
    return seed / 4294967296;
  };
}

const value = (rand: () => number) => 5 + Math.floor(rand() * 95);

export function makeData(size: number, order: Order, rand = Math.random): number[] {
  const a = Array.from({ length: size }, () => value(rand));
  if (order !== "random") a.sort((x, y) => x - y);
  if (order === "reversed") a.reverse();
  if (order === "nearly") {
    const k = Math.max(1, Math.round(size * 0.08));
    for (let t = 0; t < k; t++) {
      const i = Math.floor(rand() * (size - 1));
      [a[i], a[i + 1]] = [a[i + 1], a[i]];
    }
  }
  return a;
}

// a value from the second half of the array, so the search runs for a while.
export function pickTarget(data: number[]): number {
  const from = Math.floor(data.length * 0.45);
  return data[from + Math.floor(Math.random() * (data.length - from))];
}

export function pickMiss(data: number[]): number {
  let t;
  do t = value(Math.random);
  while (data.includes(t));
  return t;
}
