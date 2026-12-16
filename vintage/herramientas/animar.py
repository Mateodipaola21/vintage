"""Arma un video de Vintage Lamps a partir de un plan (ver guias/plan.md).

  python animar.py plan.json --controlar   solo revisa el plan
  python animar.py plan.json --prueba      video a mitad de tamaño
  python animar.py plan.json               video final
"""
import json, subprocess, sys
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

MARCA = Path(__file__).resolve().parent.parent / "marca"
FF = imageio_ffmpeg.get_ffmpeg_exe()
TAMANOS = {"9:16": (1080, 1920), "4:5": (1080, 1350), "1:1": (1080, 1080), "16:9": (1920, 1080)}
MOVIMIENTOS = ("acercar", "alejar", "subir", "bajar")
FUNDIDO = 0.4


def suave(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 4


def fuente(px, peso=500):
    f = ImageFont.truetype(str(MARCA / "Lexend.ttf"), int(px))
    f.set_variation_by_axes([peso])
    return f


def zona(formato, lugar):
    """x0, x1 y la línea donde se apoya el texto, medidos en el tamaño final."""
    W, H = TAMANOS[formato]
    if formato == "9:16":  # lo que Instagram no tapa
        return (90, 990, 250) if lugar == "arriba" else (175, 905, 1500)
    m = int(W * 0.07)
    return (m, W - m, int(H * 0.08)) if lugar == "arriba" else (m, W - m, int(H * 0.92))


def partir(texto, f, ancho):
    lineas = [""]
    for p in texto.split():
        prueba = (lineas[-1] + " " + p).strip()
        if f.getlength(prueba) <= ancho or not lineas[-1]:
            lineas[-1] = prueba
        else:
            lineas.append(p)
    return lineas


def emparejar(texto, f, ancho):
    """Renglones de largo parecido, para que no quede una palabra suelta."""
    ls = partir(texto, f, ancho)
    while len(ls) > 1 and ancho > 60:
        ancho -= 12
        otra = partir(texto, f, ancho)
        if len(otra) > len(ls) or max(f.getlength(l) for l in otra) > ancho:
            break
        ls = otra
    return ls


def componer(t, formato):
    x0, x1, y = zona(formato, t.get("lugar", "abajo"))
    px = 76 if t.get("tipo", "titulo") == "titulo" else 50
    peso = 600 if px == 76 else 450
    while True:
        f = fuente(px, peso)
        ls = partir(t["texto"], f, x1 - x0)
        if (len(ls) <= 3 and max(f.getlength(l) for l in ls) <= x1 - x0) or px < 30:
            break
        px -= 2
    ls = emparejar(t["texto"], f, x1 - x0)
    alto = int(px * 1.22)
    if t.get("lugar", "abajo") == "abajo":
        y -= alto * len(ls)
    return f, ls, alto, (x0 + x1) // 2, y


def controlar(plan, base):
    e, av = [], []
    fmt = plan.get("formato", "9:16")
    if fmt not in TAMANOS:
        return ["formato desconocido: " + str(fmt)], av
    if not plan.get("escenas"):
        return ["el plan no tiene escenas"], av
    for n, s in enumerate(plan["escenas"], 1):
        q = "escena %d: " % n
        if ("foto" in s) == ("video" in s):
            e.append(q + "tiene que llevar foto o video, uno solo")
            continue
        r = base / s.get("foto", s.get("video"))
        dur = s.get("segundos", 3)
        if not r.exists():
            e.append(q + "no encuentro " + str(r))
        elif "foto" in s:
            with Image.open(r) as im:
                if min(im.size) < 700:
                    av.append(q + "foto chica (%dx%d): se va a ver borrosa" % im.size)
        if dur < 1:
            e.append(q + "dura menos de 1 segundo")
        if s.get("movimiento", "acercar") not in MOVIMIENTOS:
            e.append(q + "movimiento desconocido")
        usados = []
        for t in s.get("textos", []):
            x = t["texto"].strip()
            de, ha = t.get("en", 0.2), t.get("hasta", dur)
            if x.endswith((",", ".")) and not x.endswith("..."):
                e.append(q + "el texto no termina en coma ni punto: " + x)
            if x.count("?") != x.count("¿") or x.count("!") != x.count("¡"):
                e.append(q + "falta abrir o cerrar un signo: " + x)
            if ha > dur or ha <= de:
                e.append(q + "el texto queda fuera de la escena: " + x)
            if ha - de < 0.8 + 0.22 * len(x.split()):
                av.append(q + "poco tiempo para leer: " + x)
            if componer(t, fmt)[0].size < 40:
                av.append(q + "texto muy largo, queda chico: " + x)
            for (l, a, b) in usados:
                if l == t.get("lugar", "abajo") and de < b and a < ha:
                    e.append(q + "dos textos se pisan " + l + ": " + x)
            usados.append((t.get("lugar", "abajo"), de, ha))
    for k in ("voz", "musica"):
        if plan.get(k) and not (base / plan[k]).exists():
            e.append("no encuentro " + plan[k])
    return e, av


class Foto:
    def __init__(self, s, base, W, H):
        im = Image.open(base / s["foto"]).convert("RGB")
        self.s, self.W, self.H, self.dur = s, W, H, s.get("segundos", 3)
        if s.get("ajuste", "llenar") == "entero":
            a = np.asarray(im)
            borde = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
            k = min(W * 0.92 / im.width, H * 0.66 / im.height)
            chica = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
            hoja = Image.new("RGB", (W, H), tuple(int(v) for v in np.median(borde, axis=0)))
            self.caja = ((W - chica.width) / 2, (H - chica.height) / 2, chica.width, chica.height)
            hoja.paste(chica, (int(self.caja[0]), int(self.caja[1])))
            im = hoja
        else:
            k = max(W / im.width, H / im.height)
            fx, fy = s.get("foco", [0.5, 0.5])
            w, h = W / k, H / k
            x = min(max(fx * im.width - w / 2, 0), im.width - w)
            y = min(max(fy * im.height - h / 2, 0), im.height - h)
            self.caja = (-x * k, -y * k, im.width * k, im.height * k)
            im = im.resize((W, H), Image.LANCZOS, box=(x, y, x + w, y + h))
        luz = s.get("encender")
        self.apagada = None
        if luz:
            a = np.asarray(im).astype(np.float32) / 255
            px = self.caja[0] + luz["punto"][0] * self.caja[2]
            py = self.caja[1] + luz["punto"][1] * self.caja[3]
            R = luz.get("radio", 0.45) * W
            Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
            d2 = (X - px) ** 2 + (Y - py) ** 2
            amplio = np.exp(-d2 / (2 * R * R))[..., None]
            nucleo = np.exp(-d2 / (2 * (R * 0.16) ** 2))[..., None]
            calida = np.array([1.0, 0.87, 0.70], np.float32)
            noche = a * np.array([0.17, 0.19, 0.25], np.float32)
            dia = a * (0.30 + 0.78 * amplio) * (1 - amplio * (1 - calida)) + nucleo * calida * 0.30
            self.apagada = Image.fromarray((noche.clip(0, 1) * 255).astype(np.uint8))
            im = Image.fromarray((dia.clip(0, 1) * 255).astype(np.uint8))
        self.im = im

    def cuadro(self, t):
        im = self.im
        if self.apagada is not None:
            k = suave((t - self.s["encender"].get("en", 0.8)) / 0.7)
            im = Image.blend(self.apagada, self.im, k)
        # El recorrido sigue un poco más allá del final para que nunca quede quieto.
        p = t / (self.dur + FUNDIDO)
        p = 0.6 * p + 0.4 * (1 - (1 - p) ** 2)
        mov, W, H = self.s.get("movimiento", "acercar"), self.W, self.H
        z = {"acercar": 1 + 0.09 * p, "alejar": 1.09 - 0.09 * p}.get(mov, 1.08)
        fx, fy = 0.5, 0.5
        if mov in ("subir", "bajar"):
            fy = 1 - p if mov == "subir" else p
        x, y = (W - W / z) * fx, (H - H / z) * fy
        return im.transform((W, H), Image.AFFINE, (1 / z, 0, x, 0, 1 / z, y), Image.BICUBIC)


class Video:
    def __init__(self, s, base, W, H, fps):
        self.W, self.H, self.ult, self.n = W, H, None, -1
        self.dur, self.fps = s.get("segundos", 3), fps
        self.p = subprocess.Popen(
            [FF, "-v", "error", "-ss", str(s.get("desde", 0)), "-i", str(base / s["video"]), "-an",
             "-vf", "scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,fps=%d" % (W, H, W, H, fps),
             "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)

    def cuadro(self, t):
        while self.n < int(round(t * self.fps)):
            b = self.p.stdout.read(self.W * self.H * 3)
            if len(b) < self.W * self.H * 3:
                if self.ult is None:
                    sys.exit("No pude leer el video")
                break
            self.ult = Image.frombytes("RGB", (self.W, self.H), b)
            self.n += 1
        return self.ult.copy()

    def cerrar(self):
        self.p.kill()
        self.p.wait()


def preparar_texto(t, formato, W, H, dur, fondo):
    """Deja el texto dibujado una sola vez; después solo cambia opacidad y altura."""
    k = W / TAMANOS[formato][0]
    f, ls, alto, cx, y = componer(t, formato)
    f = fuente(max(8, f.size * k), 600 if t.get("tipo", "titulo") == "titulo" else 450)
    capa = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(capa)
    for i, l in enumerate(ls):
        d.text((cx * k, (y + i * alto) * k), l, font=f, fill=255, anchor="ma")
    x0, y0, x1, y1 = capa.getbbox()
    clara = np.asarray(fondo.convert("L").crop((x0, y0, x1, y1))).mean() > 150
    halo = capa.filter(ImageFilter.GaussianBlur(26 * k)).point(lambda v: min(150, int(v * 1.3)))
    return {"capa": capa, "halo": halo, "color": (20, 18, 16) if clara else (255, 250, 243),
            "sombra": (255, 255, 255) if clara else (0, 0, 0), "en": t.get("en", 0.2),
            "hasta": t.get("hasta", dur), "k": k}


def poner_texto(im, t, seg):
    a = suave((seg - t["en"]) / 0.6)
    a *= 1 - suave((seg - t["hasta"] + 0.3) / 0.3)
    if a <= 0.004:
        return im
    dy = int(round((1 - suave((seg - t["en"]) / 0.6)) * 26 * t["k"]))
    im.paste(t["sombra"], (0, dy), t["halo"].point(lambda v: int(v * a)))
    im.paste(t["color"], (0, dy), t["capa"].point(lambda v: int(v * a)))
    return im


class Cierre:
    def __init__(self, c, W, H):
        self.dur, self.W, self.H = c.get("segundos", 2.5), W, H
        oscuro = c.get("fondo", "blanco") == "negro"
        self.fondo = (12, 11, 10) if oscuro else (255, 255, 255)
        logo = Image.open(MARCA / ("logo-blanco.png" if oscuro else "logo-negro.png"))
        w = int(min(W, H) * 0.56)
        self.logo = logo.resize((w, int(logo.height * w / logo.width)), Image.LANCZOS)
        self.texto, self.f = c.get("texto", "vintagelamps.com.ar"), fuente(min(W, H) * 0.037, 400)
        self.tinta = (235, 230, 222) if oscuro else (40, 38, 36)

    def cuadro(self, t):
        im = Image.new("RGB", (self.W, self.H), self.fondo)
        a, b = suave((t - 0.15) / 0.8), suave((t - 0.6) / 0.8)
        z = 1 + 0.02 * t / self.dur
        lo = self.logo.resize((int(self.logo.width * z), int(self.logo.height * z)), Image.BICUBIC)
        y = int(self.H * 0.46 - lo.height / 2)
        im.paste(lo.convert("RGB"), ((self.W - lo.width) // 2, y), lo.getchannel("A").point(lambda v: int(v * a)))
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).text((self.W / 2, self.H * 0.46 + self.logo.height * 0.78), self.texto,
                               font=self.f, fill=int(255 * b), anchor="ma")
        im.paste(self.tinta, (0, 0), m)
        return im


def sonido(plan, base, total):
    voz, mus = plan.get("voz"), plan.get("musica")
    ent, fil = [], []
    fin = "afade=t=out:st=%.2f:d=0.8" % max(0, total - 0.8)
    if voz:
        ent += ["-i", str(base / voz)]
        fil.append("[1:a]loudnorm=I=-16:TP=-1.5,aresample=48000,apad[v]")
    if mus:
        ent += ["-stream_loop", "-1", "-i", str(base / mus)]
        fil.append("[%d:a]loudnorm=I=%d:TP=-2,aresample=48000,%s[m]" % (2 if voz else 1, -30 if voz else -18, fin))
    if voz and mus:
        fil.append("[v][m]amix=inputs=2:duration=first:normalize=0[a]")
    sal = "[a]" if voz and mus else "[v]" if voz else "[m]"
    return (ent, ["-filter_complex", ";".join(fil), "-map", "0:v", "-map", sal, "-c:a", "aac", "-b:a", "192k"]) if fil else ([], ["-an"])


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) != 1:
        sys.exit(__doc__)
    ruta = Path(a[0]).resolve()
    base, plan = ruta.parent, json.loads(ruta.read_text(encoding="utf-8-sig"))
    errores, avisos = controlar(plan, base)
    for x in avisos:
        print("AVISO", x)
    for x in errores:
        print("ERROR", x)
    if errores:
        sys.exit(1)
    if "--controlar" in sys.argv:
        print("Plan correcto")
        return
    prueba = "--prueba" in sys.argv
    formato, fps = plan.get("formato", "9:16"), int(plan.get("fps", 30))
    W, H = (v // 2 // 2 * 2 if prueba else v for v in TAMANOS[formato])
    partes = []
    for s in plan["escenas"]:
        e = Foto(s, base, W, H) if "foto" in s else Video(s, base, W, H, fps)
        ref = e.im if "foto" in s else e.cuadro(0)
        partes.append((e, [preparar_texto(t, formato, W, H, e.dur, ref) for t in s.get("textos", [])]))
    if plan.get("cierre") is not False:
        partes.append((Cierre(plan.get("cierre") or {}, W, H), []))
    total = sum(p[0].dur for p in partes)
    salida = base / plan.get("salida", "video.mp4")
    if prueba:
        salida = salida.with_name(salida.stem + "-prueba.mp4")
    ent, aud = sonido(plan, base, total)
    if not ent:
        aud = ["-map", "0:v"] + aud
    ff = subprocess.Popen(
        [FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(fps), "-i", "-"]
        + ent + aud + ["-t", "%.3f" % total, "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                       "-c:v", "libx264", "-crf", "23" if prueba else "17", "-preset", "medium",
                       "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                       "-movflags", "+faststart", str(salida)], stdin=subprocess.PIPE)

    def cuadro(i, t):
        e, textos = partes[i]
        im = e.cuadro(t)
        for x in textos:
            im = poner_texto(im, x, t)
        return im

    ini, i = 0.0, 0
    for n in range(int(round(total * fps))):
        t = n / fps
        while i < len(partes) - 1 and t >= ini + partes[i][0].dur - 1e-6:
            ini += partes[i][0].dur
            i += 1
        im = cuadro(i, t - ini)
        if i and t - ini < FUNDIDO:
            x = (t - ini) / FUNDIDO
            im = Image.blend(cuadro(i - 1, partes[i - 1][0].dur + t - ini), im, x * x * (3 - 2 * x))
        ff.stdin.write(im.tobytes())
    ff.stdin.close()
    for e, _ in partes:
        if isinstance(e, Video):
            e.cerrar()
    if ff.wait():
        sys.exit("Falló el armado del video")
    print("Listo: %s (%.1f s, %dx%d)" % (salida, total, W, H))


if __name__ == "__main__":
    main()
