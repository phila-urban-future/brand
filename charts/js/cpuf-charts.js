// CPUF chart palette and helpers for D3, Observable Plot or hand-built SVG.
// Text on charts is black or white only. Headings: Bricolage Grotesque Bold. Body: Inter.
// Load the faces: https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=Inter:wght@400;500;600&display=swap
export const palette = {
  white: '#FFFFFF', black: '#000000', mulberry: '#6A1A49',
  green: '#528F6C', gold: '#DAB51A', terracotta: '#A74F39',
  sage: '#91CFA7', lime: '#DCE9A4', yellow: '#FFE587', salmon: '#FBB571', orange: '#D77A32'
};

// The chart styles the crew chose. `series` is [first mark, second mark].
export const styles = {
  'mulberry-sage-yellow': { background: palette.mulberry, text: '#FFFFFF', series: [palette.sage, palette.yellow] },
  'mulberry-lime-orange': { background: palette.mulberry, text: '#FFFFFF', series: [palette.lime, palette.orange] },
  'black-sage-yellow':    { background: palette.black,    text: '#FFFFFF', series: [palette.sage, palette.yellow] },
  'terracotta-white-salmon': { background: palette.terracotta, text: '#FFFFFF', series: [palette.white, palette.salmon] },
  'green-black-yellow': { background: palette.green, text: '#000000', series: [palette.yellow, palette.black] },
  'yellow-mulberry-green': { background: palette.yellow, text: '#000000', series: [palette.mulberry, palette.green] },
  'salmon-mulberry-terracotta': { background: palette.salmon, text: '#000000', series: [palette.mulberry, palette.terracotta] },
  'white-mulberry':       { background: palette.white,    text: '#000000', series: [palette.mulberry, palette.green] }
};

// Sequential ramps for counts on a white background. `zero` fills a cell whose value is 0.
export const ramps = {
  brand:         { stops: ['#91CFA7', '#DCE9A4', '#FFE587', '#FBB571', '#D77A32'], zero: '#F1F5E1' },
  'mulberry-tint': { stops: ['#F6EAF1', '#C98BB0', '#6A1A49'],                     zero: '#FAF4F8' }
};

const toRgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const mix = (a, b, t) => '#' + toRgb(a).map((v, i) => Math.round(v + (toRgb(b)[i] - v) * t).toString(16).padStart(2, '0')).join('');

// t in [0, 1] -> a color along a ramp.
export function rampColor(name, t) {
  const s = ramps[name].stops, n = s.length - 1;
  t = Math.max(0, Math.min(1, t));
  const i = Math.min(n - 1, Math.floor(t * n));
  return mix(s[i], s[i + 1], t * n - i);
}

// WCAG relative luminance and contrast ratio. A chart mark needs >= 3 against its background.
const lum = h => { const c = toRgb(h).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; };
export const contrast = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };

// Black or white, whichever reads on `bg`.
export const textOn = bg => (contrast('#FFFFFF', bg) >= contrast('#000000', bg) ? '#FFFFFF' : '#000000');

export const fonts = { heading: "'Bricolage Grotesque', 'Helvetica Neue', Arial, sans-serif", body: "'Inter', system-ui, sans-serif" };
