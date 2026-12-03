"use client";

import { useEffect, useState } from "react";
import type { AlgoKey, Order, Step } from "@/types";
import { ALGOS } from "@/lib/algorithms";
import { API_URL, getSteps } from "@/lib/steps";
import { makeData, pickMiss, pickTarget, seededRandom } from "@/lib/data";
import { usePlayback } from "@/lib/usePlayback";
import AlgorithmNav from "./AlgorithmNav";
import ThemeToggle from "./ThemeToggle";
import Bars from "./Bars";
import StatusLine from "./StatusLine";
import PlaybackControls from "./PlaybackControls";
import DataSettings from "./DataSettings";

const LEGEND = [
  { color: "bg-compare", label: "comparing" },
  { color: "bg-swap", label: "swapping" },
  { color: "bg-pivot", label: "pivot / key" },
  { color: "bg-sorted", label: "sorted / found" },
];

export default function Visualizer() {
  const [algo, setAlgo] = useState<AlgoKey>("quick");
  const [order, setOrder] = useState<Order>("random");
  const [size, setSize] = useState(24);
  // Seeded so the first screen is the same on server and client.
  const [data, setData] = useState(() => makeData(24, "random", seededRandom(7)));
  const [target, setTarget] = useState<number | null>(null);

  const [steps, setSteps] = useState<Step[]>([]);
  const [error, setError] = useState<string | null>(null);

  // Ask the API for new steps whenever the inputs change; ignore answers that arrive late.
  useEffect(() => {
    let current = true;
    getSteps(algo, data, target).then(
      (s) => {
        if (!current) return;
        setSteps(s);
        setError(null);
      },
      () => current && setError(`Can't reach the API at ${API_URL}.`),
    );
    return () => {
      current = false;
    };
  }, [algo, data, target]);

  const pb = usePlayback(steps.length, 34);
  const step: Step | undefined = error ? undefined : steps[pb.idx];
  const meta = ALGOS[algo];
  const isSearch = meta.kind === "search";

  const chooseAlgo = (a: AlgoKey) => {
    setAlgo(a);
    if (ALGOS[a].kind === "search" && (target === null || !data.includes(target))) setTarget(pickTarget(data));
    pb.restart();
  };

  const regenerate = (nextOrder: Order, nextSize: number) => {
    const d = makeData(nextSize, nextOrder);
    setOrder(nextOrder);
    setSize(nextSize);
    setData(d);
    if (isSearch) setTarget(pickTarget(d));
    pb.restart();
  };

  const changeTarget = (t: number) => {
    setTarget(t);
    pb.restart();
  };

  return (
    <div className="mx-auto flex w-full max-w-[960px] flex-col gap-6 py-6 min-[760px]:h-dvh">
      <header className="flex flex-wrap items-center gap-x-5 gap-y-4 min-[760px]:items-baseline min-[760px]:gap-8">
        <span className="text-[15px] font-semibold tracking-[-0.01em]">sortify</span>
        <AlgorithmNav algo={algo} onSelect={chooseAlgo} />
        <ThemeToggle />
      </header>

      <section aria-label="Visualization" className="flex min-h-0 flex-1 flex-col">
        <div className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-2">
          <h1 className="text-[28px] font-medium tracking-[-0.025em]">{meta.name}</h1>
          <span className="text-[13px] text-muted">{meta.cx}</span>
        </div>
        <p className="mt-2 max-w-[58ch] text-pretty text-muted">{meta.sub}</p>
        <div className="mt-3.5 flex flex-wrap gap-x-[18px] gap-y-1.5 text-xs text-muted">
          {LEGEND.map((l) => (
            <span key={l.label} className="inline-flex items-center gap-1.5">
              <i className={`inline-block size-2 rounded-[2px] ${l.color}`} />
              {l.label}
            </span>
          ))}
        </div>
        {/* fills the leftover height on wide screens; fixed height when stacked */}
        <div className="mt-8 flex h-[clamp(220px,42vh,380px)] flex-col min-[760px]:h-auto min-[760px]:min-h-[120px] min-[760px]:flex-1">
          {step ? (
            <Bars step={step} />
          ) : (
            <p className="grid flex-1 place-items-center text-muted">{error ?? "Loading…"}</p>
          )}
        </div>
        {step && <StatusLine step={step} writes={!!meta.writes} />}
      </section>

      <div className="flex flex-col gap-3">
        <PlaybackControls pb={pb} total={steps.length} />
        <DataSettings
          order={order}
          size={size}
          target={target}
          isSearch={isSearch}
          onOrder={(o) => regenerate(o, size)}
          onSize={(n) => regenerate(order, n)}
          onTarget={changeTarget}
          onPick={() => changeTarget(pickTarget(data))}
          onMiss={() => changeTarget(pickMiss(data))}
          onRefresh={() => regenerate(order, size)}
        />
      </div>
    </div>
  );
}
