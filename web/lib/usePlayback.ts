"use client";

import { useEffect, useState } from "react";

// slider position 0..100 maps to 1..120 steps/s on a log scale.
export const speedFrom = (pos: number) => Math.round(10 ** ((pos / 100) * Math.log10(120)) * 10) / 10;

export function usePlayback(total: number, initialIdx = 0) {
  const last = Math.max(0, total - 1);
  const [rawIdx, setIdx] = useState(initialIdx);
  const [wantsPlay, setWantsPlay] = useState(false);
  const [speedPos, setSpeedPos] = useState(45);
  const speed = speedFrom(speedPos);
  const idx = Math.min(rawIdx, last);
  // playback stops by itself on the last step.
  const playing = wantsPlay && idx < last;

  useEffect(() => {
    if (!playing) return;
    let prev = performance.now();
    let acc = 0;
    let raf = 0;
    const tick = (now: number) => {
      acc += ((now - prev) / 1000) * speed;
      prev = now;
      if (acc >= 1) {
        const k = Math.floor(acc);
        acc -= k;
        setIdx((i) => Math.min(last, i + k));
      }
      raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [playing, speed, last]);

  const toggle = () => {
    if (playing) return setWantsPlay(false);
    if (idx >= last) setIdx(0);
    setWantsPlay(true);
  };
  const seek = (i: number) => {
    setWantsPlay(false);
    setIdx(Math.max(0, Math.min(last, i)));
  };
  const step = (d: number) => seek(idx + d);
  const restart = () => seek(0);
  const end = () => seek(last);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.target instanceof HTMLInputElement && e.target.type === "number") return;
      if (e.key === " ") {
        e.preventDefault();
        toggle();
      } else if (e.key === "ArrowRight") {
        e.preventDefault();
        step(1);
      } else if (e.key === "ArrowLeft") {
        e.preventDefault();
        step(-1);
      } else if (e.key === "r" || e.key === "R") {
        restart();
      }
    };
    document.addEventListener("keydown", onKey);
    return () => document.removeEventListener("keydown", onKey);
  });

  return { idx, playing, speed, speedPos, setSpeedPos, toggle, seek, step, restart, end };
}

export type Playback = ReturnType<typeof usePlayback>;
