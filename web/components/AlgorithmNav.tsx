"use client";

import { useState } from "react";
import type { AlgoKey } from "@/types";

const GROUPS: { label: string; algos: AlgoKey[] }[] = [
  { label: "search", algos: ["linear", "binary"] },
  { label: "sort", algos: ["bubble", "selection", "insertion", "merge", "quick"] },
];

// inline on wide screens; behind a hamburger below 760px.
export default function AlgorithmNav({ algo, onSelect }: { algo: AlgoKey; onSelect: (a: AlgoKey) => void }) {
  const [open, setOpen] = useState(false);

  return (
    <>
      <button
        onClick={() => setOpen(!open)}
        aria-label="Algorithms"
        aria-expanded={open}
        aria-controls="algo-nav"
        className="order-2 grid size-6 place-items-center text-muted hover:text-ink min-[760px]:hidden"
      >
        <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" aria-hidden="true">
          <path d={open ? "M6 6l12 12M18 6 6 18" : "M4 7h16M4 12h16M4 17h16"} />
        </svg>
      </button>

      <nav
        id="algo-nav"
        aria-label="Algorithm"
        className={`${open ? "flex" : "hidden"} order-3 basis-full flex-col gap-3 min-[760px]:order-none min-[760px]:flex min-[760px]:min-w-0 min-[760px]:flex-1 min-[760px]:basis-auto min-[760px]:flex-row min-[760px]:flex-wrap min-[760px]:items-baseline min-[760px]:gap-x-[18px] min-[760px]:gap-y-1.5`}
      >
        {GROUPS.map((g, gi) => (
          <div key={g.label} className="flex flex-col gap-2.5 rounded-[14px] border border-rule px-5 py-4 min-[760px]:contents">
            <span className={`text-xs text-muted min-[760px]:text-[11px] min-[760px]:opacity-80 ${gi > 0 ? "min-[760px]:ml-3.5" : ""}`}>
              {g.label}
              <span className="hidden min-[760px]:inline"> /</span>
            </span>
            <div className="flex flex-wrap gap-x-[18px] gap-y-1.5 min-[760px]:contents">
              {g.algos.map((a) => (
                <button
                  key={a}
                  aria-pressed={a === algo}
                  onClick={() => {
                    onSelect(a);
                    setOpen(false);
                  }}
                  className="py-0.5 text-muted transition-colors hover:text-ink aria-pressed:text-ink aria-pressed:underline aria-pressed:decoration-1 aria-pressed:underline-offset-[6px]"
                >
                  {a}
                </button>
              ))}
            </div>
          </div>
        ))}
      </nav>
    </>
  );
}
