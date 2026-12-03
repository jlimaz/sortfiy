"use client";

import { useState } from "react";
import { ThemeAnimationType, useModeAnimation } from "react-theme-switch-animation";

// the label is switched with CSS from the "dark" class on <html>.
export default function ThemeToggle() {
  // the inline script in layout.tsx already set the class before hydration.
  const [isDark, setIsDark] = useState(
    () => typeof document !== "undefined" && document.documentElement.classList.contains("dark"),
  );

  const { ref, toggleSwitchTheme } = useModeAnimation({
    animationType: ThemeAnimationType.CIRCLE,
    isDarkMode: isDark,
    onDarkModeChange: (dark) => {
      setIsDark(dark);
      try {
        localStorage.setItem("sortify-theme", dark ? "dark" : "light");
      } catch {}
    },
  });

  return (
    <button
      ref={ref}
      onClick={toggleSwitchTheme}
      className="order-1 ml-auto text-[13px] text-muted hover:text-ink min-[760px]:order-none"
    >
      <span className="dark:hidden">dark</span>
      <span className="hidden dark:inline">light</span>
    </button>
  );
}
