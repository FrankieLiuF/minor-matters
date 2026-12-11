// A soft paper colour and a stronger accent, sampled independently per cover.
function coverColours(image) {
  const canvas = document.createElement('canvas');
  canvas.width = canvas.height = 60;
  const context = canvas.getContext('2d');
  context.drawImage(image, 0, 0, 60, 60);
  const pixels = context.getImageData(0, 0, 60, 60).data;
  const bins = new Map();
  for (let i = 0; i < pixels.length; i += 4) {
    const [r, g, b, alpha] = pixels.subarray(i, i + 4);
    if (alpha < 160) continue;
    const key = (r >> 5) * 64 + (g >> 5) * 8 + (b >> 5);
    if (!bins.has(key)) bins.set(key, {count: 0, r: 0, g: 0, b: 0});
    const bin = bins.get(key);
    bin.count++;
    bin.r += r;
    bin.g += g;
    bin.b += b;
  }

  const colours = [...bins.values()].sort((a, b) => b.count - a.count);
  if (!colours.length) return;
  const paper = colours[0];
  let accent = paper;
  let best = 0;
  for (const bin of colours) {
    const {r, g, b, count} = bin;
    if (count < 8) continue;
    const chroma = (Math.max(r, g, b) - Math.min(r, g, b)) / count;
    // Prefer a contrasting pigment over another shade of the paper.
    const contrast = Math.hypot(
      (r - g) / count - (paper.r - paper.g) / paper.count,
      (g - b) / count - (paper.g - paper.b) / paper.count
    );
    const score = (chroma + contrast) * Math.log1p(count);
    if (score > best) {
      accent = bin;
      best = score;
    }
  }
  function rgb(bin) {
    return 'rgb(' + [bin.r, bin.g, bin.b].map(c => Math.round(c / bin.count)).join(' ') + ')';
  }
  return [rgb(paper), rgb(accent)];
}

function tint(image, target) {
  function paint(source) {
    const colours = coverColours(source);
    if (colours) {
      target.style.setProperty('--paper', colours[0]);
      target.style.setProperty('--accent', colours[1]);
    }
  }

  function sample() {
    if (!image.naturalWidth) return;
    try {
      paint(image);
    } catch (error) {
      if (error.name !== 'SecurityError') return;
      // Request a readable copy separately, so CORS never hides the published image.
      const copy = new Image();
      copy.crossOrigin = 'anonymous';
      copy.referrerPolicy = 'no-referrer';
      copy.onload = () => paint(copy);
      // A blurred image can still supply the colours when pixel access is blocked.
      copy.onerror = () => {
        target.style.setProperty('--cover', 'url(' + JSON.stringify(image.currentSrc) + ')');
        target.classList.add('soft-cover');
      };
      copy.src = image.currentSrc;
    }
  }
  if (image.complete) sample();
  else image.addEventListener('load', sample, {once: true});
}

const cover = document.querySelector('.issue .plate img, .issue img');
if (cover) tint(cover, document.body);
for (const image of document.querySelectorAll('.issue-list img')) {
  tint(image, image.closest('li'));
}
