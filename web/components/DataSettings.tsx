import type { Order } from "@/types";

const ORDERS: { key: Order; label: string }[] = [
  { key: "random", label: "random" },
  { key: "nearly", label: "nearly sorted" },
  { key: "reversed", label: "reversed" },
  { key: "sorted", label: "sorted" },
];

type Props = {
  order: Order;
  size: number;
  target: number | null;
  isSearch: boolean;
  onOrder: (o: Order) => void;
  onSize: (n: number) => void;
  onTarget: (t: number) => void;
  onPick: () => void;
  onMiss: () => void;
  onRefresh: () => void;
};

const SETTING = "flex min-w-0 flex-col justify-between gap-2.5";
const ROW = "flex min-h-[30px] items-center gap-3.5";
const LABEL = "text-xs text-muted";
const LINK = "text-[13px] text-muted hover:text-ink";

export default function DataSettings(p: Props) {
  const commitTarget = (raw: string) => {
    const v = parseInt(raw, 10);
    if (!isNaN(v) && v !== p.target) p.onTarget(v);
  };

  return (
    <div className="card text-[13px]">
      <div className={SETTING}>
        <span className={LABEL}>order</span>
        <div className="flex gap-0.5 self-stretch rounded-[9px] bg-out p-[3px] min-[760px]:self-start">
          {ORDERS.map((o) => (
            <button
              key={o.key}
              aria-pressed={o.key === p.order}
              onClick={() => p.onOrder(o.key)}
              className="flex-1 whitespace-nowrap rounded-[7px] px-1 py-1 text-xs text-muted min-[760px]:flex-none min-[760px]:px-3 min-[760px]:text-[13px] hover:text-ink aria-pressed:bg-ink aria-pressed:text-bg"
            >
              {o.label}
            </button>
          ))}
        </div>
      </div>

      <div className={`${SETTING} flex-1`}>
        <label htmlFor="size" className={LABEL}>array size</label>
        <div className={ROW}>
          <input
            id="size"
            type="range"
            className="slider"
            min={8}
            max={96}
            value={p.size}
            onChange={(e) => p.onSize(+e.target.value)}
            style={{ "--p": `${((p.size - 8) / 88) * 100}%` } as React.CSSProperties}
          />
          <output className="tabular-nums">{p.size}</output>
        </div>
      </div>

      {p.isSearch && (
        <div className={SETTING}>
          <label htmlFor="target" className={LABEL}>search target</label>
          <div className={ROW}>
            <input
              id="target"
              key={p.target}
              type="number"
              min={1}
              max={99}
              defaultValue={p.target ?? ""}
              onBlur={(e) => commitTarget(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && commitTarget(e.currentTarget.value)}
              className="number-input w-[4ch] border-b border-rule bg-transparent pb-px text-center tabular-nums"
            />
            <button className={LINK} onClick={p.onPick}>pick one</button>
            <button className={LINK} onClick={p.onMiss}>try a miss</button>
          </div>
        </div>
      )}

      <button
        onClick={p.onRefresh}
        title="New array"
        aria-label="New array"
        className="grid place-items-center px-6 py-0 text-muted hover:bg-out hover:text-ink max-[759px]:px-5 max-[759px]:py-3.5"
      >
        <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
          <path d="M21 12a9 9 0 1 1-2.64-6.36" />
          <path d="M21 3v6h-6" />
        </svg>
      </button>
    </div>
  );
}
