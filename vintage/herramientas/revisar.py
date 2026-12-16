"""Hoja de control de un video: 8 cuadros con la zona que tapa Instagram marcada en rojo.

  python revisar.py video.mp4 [hoja.jpg]
"""
import re, subprocess, sys
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw

FF = imageio_ffmpeg.get_ffmpeg_exe()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    v = Path(sys.argv[1]).resolve()
    if not v.exists():
        sys.exit("No encuentro " + str(v))
    hoja = Path(sys.argv[2]) if len(sys.argv) > 2 else v.with_name(v.stem + "-control.jpg")
    info = subprocess.run([FF, "-i", str(v)], capture_output=True, text=True, encoding="utf-8", errors="ignore").stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", info).groups()
    dur = int(h) * 3600 + int(m) * 60 + float(s)
    W, H = map(int, re.search(r"Video:.*?(\d{3,5})x(\d{3,5})", info).groups())
    alto, ancho = 640, int(640 * W / H) // 2 * 2
    lienzo = Image.new("RGB", (ancho * 4 + 50, alto * 2 + 70), (40, 40, 40))
    n = 8
    for i in range(n):
        t = dur * (i + 0.5) / n
        b = subprocess.run([FF, "-v", "error", "-ss", "%.3f" % t, "-i", str(v), "-frames:v", "1", "-vf",
                            "scale=%d:%d" % (ancho, alto), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           capture_output=True).stdout
        im = Image.frombytes("RGB", (ancho, alto), b)
        if np.asarray(im).std() < 2:
            print("AVISO: cuadro liso o vacío en %.1f s" % t)
        if abs(W / H - 9 / 16) < 0.01:
            k = alto / 1920
            rojo = Image.new("RGB", im.size, (230, 30, 30))
            mas = Image.new("L", im.size, 0)
            d = ImageDraw.Draw(mas)
            for c in ((0, 0, 1080, 217), (0, 1545, 1080, 1920), (907, 1168, 1080, 1545), (0, 217, 49, 1545), (1030, 217, 1080, 1168)):
                d.rectangle([x * k for x in c], fill=70)
            im.paste(rojo, (0, 0), mas)
        x, y = 10 + (i % 4) * (ancho + 10), 25 + (i // 4) * (alto + 30)
        lienzo.paste(im, (x, y))
        ImageDraw.Draw(lienzo).text((x, y - 14), "%.1f s" % t, fill="white")
    lienzo.save(hoja, quality=90)
    print("%.1f s, %dx%d, %s" % (dur, W, H, "con sonido" if "Audio:" in info else "sin sonido"))
    print("Hoja:", hoja)


if __name__ == "__main__":
    main()
