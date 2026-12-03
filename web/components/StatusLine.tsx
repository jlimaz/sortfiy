import type { Step } from "@/types";

export default function StatusLine({ step, writes }: { step: Step; writes: boolean }) {
  return (
    <div className="mt-3.5 flex flex-wrap justify-between gap-x-6 gap-y-2">
      <p className="min-w-0">{step.message}</p>
      <p className="flex gap-5 text-[13px] text-muted tabular-nums max-[560px]:gap-3.5">
        <span><span className="text-ink">{step.comparisons}</span> comparisons</span>
        <span><span className="text-ink">{step.swaps}</span> {writes ? "writes" : "swaps"}</span>
      </p>
    </div>
  );
}
