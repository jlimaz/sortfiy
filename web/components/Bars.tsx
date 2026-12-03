import type { Step } from "@/types";

type BarState = "default" | "out" | "done" | "pivot" | "compare" | "swap" | "found";

const COLORS: Record<BarState, string> = {
  default: "bg-bar",
  out: "bg-out",
  done: "bg-sorted",
  pivot: "bg-pivot",
  compare: "bg-compare",
  swap: "bg-swap",
  found: "bg-sorted",
};

const LABELED: BarState[] = ["compare", "swap", "pivot", "found"];

function barState(step: Step, i: number): BarState {
  let s: BarState = "default";
  if (step.range && (i < step.range[0] || i > step.range[1])) s = "out";
  if (step.sorted.includes(i)) s = "done";
  if (step.pivot === i) s = "pivot";
  if (step.highlight.includes(i)) s = step.highlightType;
  if (step.found === i) s = "found";
  return s;
}

export default function Bars({ step }: { step: Step }) {
  const n = step.array.length;
  const max = Math.max(...step.array, 1);
  const gap = n > 64 ? 1 : n > 32 ? 2 : 3;

  const groups: Record<number, string[]> = {};
  for (const [name, i] of Object.entries(step.pointers)) {
    if (i >= 0 && i < n) (groups[i] ??= []).push(name);
  }

  return (
    <div className="flex min-h-0 flex-1 flex-col">
      <div className="flex min-h-0 flex-1 items-end" style={{ gap }}>
        {step.array.map((v, i) => {
          const s = barState(step, i);
          return (
            <div
              key={i}
              className={`relative min-w-0 flex-1 transition-[height,background-color] duration-100 ease-linear motion-reduce:transition-none ${COLORS[s]}`}
              style={{ height: `${Math.max(2, (v / max) * 100)}%` }}
            >
              {n <= 32 && LABELED.includes(s) && (
                <span className="absolute bottom-full left-1/2 -translate-x-1/2 pb-1.5 text-[10.5px]">{v}</span>
              )}
            </div>
          );
        })}
      </div>
      <div className="relative mt-[3px] h-[30px]">
        <div className="absolute inset-x-0 top-0 h-[3px] rounded-full bg-bar" />
        {Object.entries(groups).map(([i, names]) => (
          <span
            key={names.join(" ")}
            className="absolute top-2.5 -translate-x-1/2 whitespace-nowrap text-[11px] transition-[left] duration-100 ease-linear motion-reduce:transition-none"
            style={{ left: `${((+i + 0.5) / n) * 100}%` }}
          >
            {names.join(" ")}
          </span>
        ))}
      </div>
    </div>
  );
}
