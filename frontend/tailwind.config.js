/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
    "./pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        // The accent of the whole site: the turquoise of Samarkand tilework.
        blue: {
          50: "#eefbfb",
          100: "#d3f4f4",
          200: "#aae8ea",
          300: "#6fd5da",
          400: "#2fb8c2",
          500: "#1598a5",
          600: "#0b7886",
          700: "#0c606e",
          800: "#104e5a",
          900: "#12414c",
          950: "#052a33",
        },
      },
    },
  },
  plugins: [],
};

