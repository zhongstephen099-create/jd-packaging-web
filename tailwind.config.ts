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
        // 奢华工业风色板
        industry: {
          black: "#0A0A0A",    // 深邃哑光黑
          slate: "#1C1C1E",    // 工业灰色
          gold: "#D4AF37",     // 经典金 (Metallic Gold)
          "gold-light": "#F1D592", // 亮金 (用于高光)
          "gold-dark": "#996515",  // 暗金 (用于阴影)
        },
      },
      fontFamily: {
        // 建议使用具有高级感的非衬线或机械感字体
        sans: ["Inter", "system-ui", "sans-serif"],
        mono: ["Space Mono", "monospace"],
      },
      backgroundImage: {
        "gold-gradient": "linear-gradient(135deg, #C5A059 0%, #E0C28B 50%, #8C6D39 100%)",
      },
    },
  },
  plugins: [],
};
export default config;
