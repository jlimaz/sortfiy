import type { AlgoKey, Step } from "@/types";

export const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

// steps come from the FastAPI backend (POST /trace/{algorithm}).
export async function getSteps(algo: AlgoKey, array: number[], target: number | null): Promise<Step[]> {
  const res = await fetch(`${API_URL}/trace/${algo}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ array, target }),
  });
  if (!res.ok) throw new Error(`API returned ${res.status}`);
  return res.json();
}
