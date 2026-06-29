import zlib, struct, sys

def make_png(path, size, bg=(24,119,242), fg=(255,255,255)):
    w = h = size
    px = [[bg for _ in range(w)] for _ in range(h)]

    # Draw a simple block "F" centered, scaled to icon size
    s = size / 100.0
    def rect(x0,y0,x1,y1):
        x0,y0,x1,y1 = int(x0*s),int(y0*s),int(x1*s),int(y1*s)
        for y in range(max(0,y0), min(h,y1)):
            for x in range(max(0,x0), min(w,x1)):
                px[y][x] = fg

    # F glyph built from 3 bars (vertical stem + two horizontal bars)
    rect(30, 22, 44, 78)   # vertical stem
    rect(30, 22, 70, 36)   # top bar
    rect(30, 46, 62, 60)   # middle bar

    raw = bytearray()
    for y in range(h):
        raw.append(0)  # filter type 0
        for x in range(w):
            r,g,b = px[y][x]
            raw += bytes((r,g,b))

    def chunk(tag, data):
        c = tag + data
        return struct.pack('>I', len(data)) + c + struct.pack('>I', zlib.crc32(c) & 0xffffffff)

    sig = b'\x89PNG\r\n\x1a\n'
    ihdr = struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)
    idat = zlib.compress(bytes(raw), 9)
    png = sig + chunk(b'IHDR', ihdr) + chunk(b'IDAT', idat) + chunk(b'IEND', b'')

    with open(path, 'wb') as f:
        f.write(png)

if __name__ == '__main__':
    base = sys.argv[1] if len(sys.argv) > 1 else '.'
    make_png(f'{base}/icon-192.png', 192)
    make_png(f'{base}/icon-512.png', 512)
    make_png(f'{base}/apple-touch-icon.png', 180)
    print('done')
