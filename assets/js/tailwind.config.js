tailwind.config = {
  theme: {
    extend: {
      colors: {
        primary: "#4F46E5", // Indigo-600
        secondary: "#6B7280", // Gray-600
        accent: "#F97316", // Orange-500
        neutral: "#F9FAFB", // Gray-50
        "base-100": "#FFFFFF", // Pure white
        "base-content": "#1F2937", // Gray-800
        info: "#3ABFF8", // Light blue
        success: "#36D399", // Green
        warning: "#FBBD23", // Yellow
        error: "#F87272", // Red
      },
      fontFamily: {
        sans: [
          "Inter",
          "ui-sans-serif",
          "system-ui",
          "-apple-system",
          "BlinkMacSystemFont",
          '"Segoe UI"',
          "Roboto",
          '"Helvetica Neue"',
          "Arial",
          '"Noto Sans"',
          "sans-serif",
          '"Apple Color Emoji"',
          '"Segoe UI Emoji"',
          '"Segoe UI Symbol"',
          '"Noto Color Emoji"',
        ],
        serif: [
          "Merriweather",
          "ui-serif",
          "Georgia",
          "Cambria",
          '"Times New Roman"',
          "Times",
          "serif",
        ],
      },
    },
  },
};
