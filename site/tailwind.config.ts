import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        background: "#050711",
        cardBg: "#0b1022",
        neonCyan: "#22d3ee",
        neonViolet: "#a855f7",
        neonGreen: "#10b981",
      },
    },
  },
  plugins: [],
};
export default config;
