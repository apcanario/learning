// A screenshot's pixels, for the contrast of a hero's texts (restructure C5, S5): verify.py read them with PIL. Chromium
// writes 8-bit RGB or RGBA, not interlaced; anything else is an error, never a guess.
import * as zlib from 'zlib';

export type Png = { width: number; height: number; /** [r, g, b] at (x, y); outside the image black, as PIL's crop */ at: (x: number, y: number) => number };

export function png(buf: Buffer): Png {
  if (buf.readUInt32BE(0) !== 0x89504e47) throw new Error('not a PNG');
  let width = 0, height = 0, bpp = 0;
  const data: Buffer[] = [];
  for (let i = 8; i < buf.length;) {
    const len = buf.readUInt32BE(i), type = buf.toString('latin1', i + 4, i + 8), body = buf.subarray(i + 8, i + 8 + len);
    if (type === 'IHDR') {
      width = body.readUInt32BE(0); height = body.readUInt32BE(4);
      if (body[8] !== 8 || (body[9] !== 2 && body[9] !== 6) || body[12]) throw new Error(`PNG of depth ${body[8]}, colour type ${body[9]}, interlace ${body[12]}: not read`);
      bpp = body[9] === 6 ? 4 : 3;
    } else if (type === 'IDAT') data.push(body);
    i += 12 + len;
  }
  const raw = zlib.inflateSync(Buffer.concat(data)), stride = width * bpp, out = Buffer.alloc(stride * height);
  for (let y = 0; y < height; y++) {
    const f = raw[y * (stride + 1)], src = y * (stride + 1) + 1, row = y * stride;
    for (let x = 0; x < stride; x++) {
      const a = x >= bpp ? out[row + x - bpp] : 0, b = y ? out[row + x - stride] : 0, c = x >= bpp && y ? out[row + x - stride - bpp] : 0;
      let v = raw[src + x];
      if (f === 1) v += a;
      else if (f === 2) v += b;
      else if (f === 3) v += (a + b) >> 1;
      else if (f === 4) { const p = a + b - c, pa = Math.abs(p - a), pb = Math.abs(p - b), pc = Math.abs(p - c); v += pa <= pb && pa <= pc ? a : pb <= pc ? b : c; }
      else if (f) throw new Error(`PNG filter ${f}`);
      out[row + x] = v & 255;
    }
  }
  return { width, height, at: (x, y) => { if (x < 0 || y < 0 || x >= width || y >= height) return 0; const i = y * stride + x * bpp; return (out[i] << 16) | (out[i + 1] << 8) | out[i + 2]; } };
}

/** The colours of the box (x0, y0) to (x1, y1), as PIL's crop and getcolors. */
export function colours(img: Png, x0: number, y0: number, x1: number, y1: number): [number, number, number][] {
  const seen = new Set<number>();
  for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) seen.add(img.at(x, y));
  return [...seen].map(c => [c >> 16, (c >> 8) & 255, c & 255]);
}

export const lum = (c: number[]) => {
  const f = (v: number) => v / 255 <= 0.04045 ? (v / 255) / 12.92 : Math.pow((v / 255 + 0.055) / 1.055, 2.4);
  return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]);
};
