import type { Playback } from "@/lib/usePlayback";

const ICON = "grid size-5 place-items-center text-muted hover:text-ink";

export default function PlaybackControls({ pb, total }: { pb: Playback; total: number }) {
  const last = Math.max(0, total - 1);
  const progress = last > 0 ? (pb.idx / last) * 100 : 0;

  return (
    <div className="card">
      <div className="flex items-center justify-center gap-5">
        <button className={ICON} onClick={pb.restart} title="Restart (R)" aria-label="Restart">
          <svg viewBox="0 0 16 16" className="size-3.5 fill-current"><path d="M3 2h1.6v12H3zM6 8l7-5.5v11z" /></svg>
        </button>
        <button className={ICON} onClick={() => pb.step(-1)} title="Step back (←)" aria-label="Step back">
          <svg viewBox="0 0 16 16" className="size-3.5 fill-current"><path d="M11 2.5 4 8l7 5.5z" /></svg>
        </button>
        <button
          className="grid size-9 place-items-center rounded-full bg-ink text-bg hover:opacity-85"
          onClick={pb.toggle}
          title="Play / pause (Space)"
          aria-label={pb.playing ? "Pause" : "Play"}
        >
          <svg viewBox="0 0 16 16" className="size-3.5 fill-current">
            <path d={pb.playing ? "M4 2.5h3v11H4zM9 2.5h3v11H9z" : "M5 2.5 13 8l-8 5.5z"} />
          </svg>
        </button>
        <button className={ICON} onClick={() => pb.step(1)} title="Step forward (→)" aria-label="Step forward">
          <svg viewBox="0 0 16 16" className="size-3.5 fill-current"><path d="M5 2.5 12 8l-7 5.5z" /></svg>
        </button>
        <button className={ICON} onClick={pb.end} title="Skip to end" aria-label="Skip to end">
          <svg viewBox="0 0 16 16" className="size-3.5 fill-current"><path d="M13 2h-1.6v12H13zM10 8 3 2.5v11z" /></svg>
        </button>
      </div>

      <div className="flex min-w-0 flex-1 items-center gap-3.5">
        <input
          type="range"
          className="slider"
          aria-label="Timeline"
          min={0}
          max={last}
          value={pb.idx}
          onChange={(e) => pb.seek(+e.target.value)}
          style={{ "--p": `${progress}%` } as React.CSSProperties}
        />
        <output className="whitespace-nowrap text-xs text-muted tabular-nums">{pb.idx} / {last}</output>
      </div>

      <div className="flex items-center gap-3 text-[13px] text-muted">
        <label htmlFor="speed" className="text-xs">speed</label>
        <input
          id="speed"
          type="range"
          className="slider min-[760px]:w-[120px]"
          min={0}
          max={100}
          value={pb.speedPos}
          onChange={(e) => pb.setSpeedPos(+e.target.value)}
          style={{ "--p": `${pb.speedPos}%` } as React.CSSProperties}
        />
        <output className="w-[5ch] text-xs tabular-nums">{pb.speed}/s</output>
      </div>
    </div>
  );
}
