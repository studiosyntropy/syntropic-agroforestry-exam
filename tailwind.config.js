// Studio Syntropy design system 2.0 (exam 2.6), family 森林 Forest; the Night theme follows the phone.
// Since exam 2.6.1 Tailwind is compiled at build time (npm run build), so nothing loads from outside.
// The app's emerald and stone classes take their colours from CSS variables (RGB channels, so opacity steps
// such as bg-white/80 keep working), set in index.html for the light and the Night theme.
const v = (n) => `rgb(var(--${n}) / <alpha-value>)`;
const scale = (p, steps) => Object.fromEntries(steps.map((s) => [s, v(`${p}-${s}`)]));

/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './*.{ts,tsx}', './components/**/*.{ts,tsx}', './services/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        emerald: scale('em', [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]),
        stone: scale('st', [50, 100, 200, 300, 400, 500, 600, 700, 800, 900]),
        white: v('x-card'), black: v('x-scrim'), paper: v('x-paper'),
        sun: v('x-sun'), suntext: v('x-sun-text'), onsun: v('x-on-sun'),
        // design system 2.0.2 feedback: moss = fits here, clay = doesn't fit here (always with words and an icon)
        moss: v('x-fits'), clay: v('x-clay'),
        // certificate: the student's name in Magpie blue, the score in Djulis wine
        magpie: v('x-magpie'), djulis: v('x-djulis')
      },
      // focus rings in the 2.0 focus colour
      ringColor: { emerald: { 500: v('x-focus') } },
      fontFamily: {
        sans: ['Inter', '"Noto Sans TC"', '"PingFang TC"', '"Microsoft JhengHei"', 'system-ui', 'sans-serif'],
        serif: ['Inter', '"Noto Sans TC"', '"PingFang TC"', '"Microsoft JhengHei"', 'system-ui', 'sans-serif']
      },
      // design system 2.0: no shadows
      boxShadow: { sm: 'none', DEFAULT: 'none', md: 'none', lg: 'none', xl: 'none', '2xl': 'none', inner: 'none' }
    }
  }
};
