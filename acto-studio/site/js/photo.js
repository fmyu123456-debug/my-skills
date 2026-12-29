export function fitSize(w, h, max = 1600) {
  const scale = Math.min(1, max / Math.max(w, h));
  return { w: Math.round(w * scale), h: Math.round(h * scale) };
}

// Decodes any image the browser can read (HEIC only where the browser supports it)
// and re-encodes it as a JPEG no longer than 1600px on the long side.
export async function toJpegDataUrl(file) {
  let bmp;
  try { bmp = await createImageBitmap(file); } catch { throw new Error('decode'); }
  const { w, h } = fitSize(bmp.width, bmp.height);
  const canvas = document.createElement('canvas');
  canvas.width = w; canvas.height = h;
  const ctx = canvas.getContext('2d');
  ctx.fillStyle = '#fff';
  ctx.fillRect(0, 0, w, h);
  ctx.drawImage(bmp, 0, 0, w, h);
  bmp.close?.();
  return canvas.toDataURL('image/jpeg', 0.85);
}
