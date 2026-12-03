import type { Metadata } from "next";
import { Poppins } from "next/font/google";
import "./globals.css";

const poppins = Poppins({
  variable: "--font-poppins",
  subsets: ["latin"],
  weight: ["400", "500", "600"],
});

export const metadata: Metadata = {
  title: "Sortify",
};

// Sets the "dark" class before first paint: saved choice, else light.
const themeScript = `(function(){var t;try{t=localStorage.getItem("sortify-theme")}catch(e){}document.documentElement.classList.toggle("dark",t==="dark")})()`;

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en" className={poppins.variable} suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: themeScript }} />
      </head>
      <body className="bg-bg px-4 font-sans text-sm text-ink antialiased">{children}</body>
    </html>
  );
}
