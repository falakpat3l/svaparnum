// Save a picture of the map as it looks now: the globe with its arrows, the
// title, the colour key and where the figures come from. It is made on the
// device and nothing is uploaded. On phones it opens the share sheet, on
// computers it is downloaded.
import { mapColors, currentView } from './theme.js';
import { framePadding, isPhone } from './fly.js';
import { redrawFlows } from './flow.js';

const WIDE = 1600; // the picture's width in pixels, at least
const MOST = 14e6; // phones refuse canvases much bigger than this
const MONO = "'JetBrains Mono', ui-monospace, Menlo, Consolas, monospace";
const SANS = "Inter, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif";
const words = (el) => (el?.textContent || '').replace(/\s+/g, ' ').trim();

// The part of the screen to keep: centred on the map's middle, close around a
// whole globe, and not wider or taller than people expect when it is shared.
export function frameOf(w, h, pad, phone = false, globe = Infinity) {
  const cx = (pad.left + w - pad.right) / 2, cy = (pad.top + h - pad.bottom) / 2;
  let hw = Math.min(cx, w - cx), hh = Math.min(cy, h - cy);
  if (!phone) hw = Math.min(hw, hh * 1.7);
  hh = Math.min(hh, hw * 1.15);
  if (globe * 1.15 < hh && globe * 1.15 < hw) [hw, hh] = [Math.min(hw, globe * 1.7), globe * 1.15];
  return { x: Math.round(cx - hw), y: Math.round(cy - hh), w: Math.round(hw * 2), h: Math.round(hh * 2) };
}

// The map draws straight to the graphics card and wipes its sheet afterwards,
// so the copy has to be made in the same moment it draws.
function grab(map, frame) {
  return new Promise((done, fail) => {
    const before = map.getPixelRatio();
    const box = map.getContainer();
    const want = Math.min(Math.max(before, WIDE / frame.w), Math.sqrt(MOST / (box.clientWidth * box.clientHeight)), 4);
    const back = () => want !== before && map.setPixelRatio(before);
    const late = setTimeout(() => {
      map.off('render', copy);
      back();
      fail(new Error('The map did not draw in time'));
    }, 6000);
    let turns = 0;
    function copy() {
      turns += 1;
      if (turns < 2) return map.triggerRepaint(); // the first one can still be at the old size
      map.off('render', copy);
      clearTimeout(late);
      try {
        const sheet = map.getCanvas();
        const k = sheet.width / box.clientWidth;
        const out = document.createElement('canvas');
        out.width = Math.round(frame.w * k);
        out.height = Math.round(frame.h * k);
        const g = out.getContext('2d');
        g.fillStyle = mapColors().space;
        g.fillRect(0, 0, out.width, out.height);
        redrawFlows();
        for (const layer of [sheet, ...box.querySelectorAll('.flow-sheet')]) {
          if (layer.width) g.drawImage(layer, frame.x * k, frame.y * k, frame.w * k, frame.h * k, 0, 0, out.width, out.height);
        }
        done(out);
      } catch (e) {
        fail(e);
      } finally {
        back();
      }
      return undefined;
    }
    if (want !== before) map.setPixelRatio(want);
    map.on('render', copy);
    map.triggerRepaint();
  });
}

// Text cut to fit, with dots.
function fit(g, text, room) {
  if (g.measureText(text).width <= room) return text;
  let t = text;
  while (t.length > 1 && g.measureText(`${t}...`).width > room) t = t.slice(0, -1);
  return `${t.trim()}...`;
}

// The colour key, read from the one on the page, so the two always agree.
function readKey() {
  const el = document.getElementById('legend');
  const ends = [...(el?.querySelectorAll('.ends span') || [])].map(words);
  return {
    title: words(el?.querySelector('.legend-title')),
    ramp: [...(el?.querySelectorAll('.ramp span') || [])].map((s) => s.style.background).filter(Boolean),
    ends,
    way: el?.querySelector('.way-key') ? [...el.querySelectorAll('.way-key span')].map(words) : null,
    source: words(el?.querySelector('.source')),
  };
}

export async function makePicture(map) {
  const box = map.getContainer();
  const globe = (512 * 2 ** map.getZoom()) / (2 * Math.PI) / Math.cos((map.getCenter().lat * Math.PI) / 180); // its radius on screen
  const view = await grab(map, frameOf(box.clientWidth, box.clientHeight, framePadding(), isPhone(), globe));
  await document.fonts?.load?.(`500 20px ${MONO}`).catch(() => {});
  const css = getComputedStyle(document.documentElement);
  const color = (name, or) => css.getPropertyValue(name).trim() || or;
  const ink = color('--ink', '#f6f0e2'), soft = color('--soft', '#a39a86'), accent = color('--accent', '#e5b84b');
  const key = readKey();
  const W = view.width, u = W / 1000; // one unit: a thousandth of the width
  const top = 92 * u, bottom = (key.ramp.length ? 112 : 58) * u, edge = 30 * u;
  const out = document.createElement('canvas');
  out.width = W;
  out.height = Math.round(top + view.height + bottom);
  const g = out.getContext('2d');
  g.fillStyle = mapColors().space;
  g.fillRect(0, 0, W, out.height);
  if (currentView() === 'Old screen' && 'filter' in g) g.filter = 'contrast(1.2) saturate(1.5) brightness(1.1)';
  g.drawImage(view, 0, top);
  g.filter = 'none';
  g.textBaseline = 'alphabetic';

  // Above: the place, and what the colours mean.
  g.font = `500 ${30 * u}px ${MONO}`;
  g.fillStyle = accent;
  g.fillText(fit(g, (words(document.querySelector('#crumbs h1')) || 'Svaparnum').toUpperCase(), W * 0.6), edge, 48 * u);
  g.font = `400 ${17 * u}px ${SANS}`;
  g.fillStyle = ink;
  g.fillText(fit(g, key.title, W - 2 * edge), edge, 76 * u);
  g.textAlign = 'right';
  g.font = `400 ${14 * u}px ${MONO}`;
  g.fillStyle = soft;
  g.fillText(new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' }), W - edge, 44 * u);

  // Below: the key on the left, the name and address on the right.
  let y = top + view.height + 34 * u;
  g.font = `500 ${19 * u}px ${MONO}`;
  g.fillStyle = accent;
  g.fillText('Svaparnum', W - edge, y);
  g.font = `400 ${14 * u}px ${MONO}`;
  g.fillStyle = ink;
  g.fillText('falakpatel.com/svaparnum', W - edge, y + 22 * u);
  g.textAlign = 'left';
  if (key.ramp.length) {
    const wide = 380 * u, one = wide / key.ramp.length;
    key.ramp.forEach((c, i) => {
      g.fillStyle = c;
      g.fillRect(edge + i * one, y - 14 * u, one - 2 * u, 9 * u);
    });
    g.font = `400 ${14 * u}px ${MONO}`;
    g.fillStyle = ink;
    g.fillText(key.ends[0] || '', edge, y + 14 * u);
    g.textAlign = 'right';
    g.fillText(key.ends[1] || '', edge + wide, y + 14 * u);
    g.textAlign = 'left';
    if (key.way && document.querySelector('.flow-sheet')) g.fillText(`Arrows: ${key.way.join(' to ').toLowerCase()}`, edge, y + 36 * u);
    y += 56 * u;
  }
  g.font = `400 ${12.5 * u}px ${SANS}`;
  g.fillStyle = soft;
  const from = key.source || (key.way ? 'Sources: UN Comtrade, IMF PortWatch, World Bank. The way of each flow is an estimate.' : 'Open public data');
  g.fillText(fit(g, `\u00a9 OpenStreetMap contributors. ${from.replace(/\.$/, '')}.`, W - 2 * edge), edge, y);
  return new Promise((done, fail) => out.toBlob((b) => (b ? done(b) : fail(new Error('No picture'))), 'image/png'));
}

export function setupPicture(map, ui) {
  const button = document.getElementById('picture');
  button.addEventListener('click', async () => {
    if (button.disabled) return;
    button.disabled = true;
    ui.toast('Making the picture');
    try {
      const blob = await makePicture(map);
      const place = words(document.querySelector('#crumbs h1')).toLowerCase().normalize('NFD').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
      const file = new File([blob], `svaparnum-${place || 'map'}.png`, { type: 'image/png' });
      if (isPhone() && navigator.canShare?.({ files: [file] })) {
        await navigator.share({ files: [file] });
      } else {
        const a = document.createElement('a');
        a.href = URL.createObjectURL(file);
        a.download = file.name;
        a.click();
        setTimeout(() => URL.revokeObjectURL(a.href), 20000);
        ui.toast('Picture saved in your downloads.');
      }
    } catch (e) {
      if (e.name !== 'AbortError') ui.toast('The picture could not be made. A screenshot works too.'); // AbortError: you closed the share sheet
    } finally {
      button.disabled = false;
    }
  });
}
