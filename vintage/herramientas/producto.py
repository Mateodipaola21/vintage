"""Baja los datos y las fotos de un producto desde la tienda de Vintage Lamps.

  python producto.py buscar farol
  python producto.py bajar "CO 601" CARPETA
"""
import html, io, json, re, sys, unicodedata, urllib.parse, urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TIENDA = "tienda.vintagelamps.com.ar"


def simple(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def buscar(q):
    cat = json.loads((AQUI.parent / "catalogo.json").read_text(encoding="utf-8"))
    palabras = [simple(p) for p in q.split()]
    junto = simple(q)
    exactos = [p for p in cat if junto in simple(p["nombre"]) or junto in simple(p["id"])]
    return exactos or [p for p in cat if all(w in simple(p["nombre"] + p["id"]) for w in palabras)]


def pedir(url):
    r = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(r, timeout=40) as f:
        return f.read()


def texto(h):
    h = re.sub(r"<(br|/p|/h\d|/li|/div)[^>]*>", "\n", h, flags=re.I)
    h = html.unescape(re.sub(r"<[^>]+>", "", h)).replace("\xa0", " ")
    return "\n".join(l.strip() for l in h.splitlines() if l.strip())


def bajar(q, carpeta):
    from PIL import Image
    if q.startswith("http"):
        if urllib.parse.urlparse(q).hostname != TIENDA:
            sys.exit("Solo bajo productos de " + TIENDA)
        p = {"url": q, "nombre": q}
    else:
        r = buscar(q)
        if len(r) != 1:
            print("Encontré %d productos. Elegí uno y pasá su link:" % len(r))
            for x in r[:25]:
                print("-", x["nombre"], "|", x["url"])
            sys.exit(2)
        p = r[0]
    t = pedir(p["url"]).decode("utf-8", "ignore")
    d = Path(carpeta)
    (d / "fotos").mkdir(parents=True, exist_ok=True)
    ficha = {"nombre": p["nombre"], "url": p["url"]}
    for k in ("revisar", "fotos_chicas"):
        if k in p:
            ficha[k] = p[k]
    m = re.search(r'data-variants="([^"]+)"', t)
    if m:
        ficha["variantes"] = [
            {"opciones": [v[k] for k in ("option0", "option1", "option2") if v.get(k)],
             "precio": v.get("price_short"), "disponible": v.get("available")}
            for v in json.loads(html.unescape(m.group(1)))]
    i = t.find('class="user-content')
    if i > 0:
        bloque = t[t.find(">", i) + 1:i + 20000]
        fin = bloque.find("</div>")
        ficha["descripcion"] = texto(bloque[:fin if fin > 0 else 6000])
    # Las fotos del producto están antes de la descripción; después vienen los relacionados.
    zona = (t[:i] if i > 0 else t).replace("\\/", "/")
    urls = []
    for u in re.findall(r"//[^\s\"'&]+/products/[^\s\"'&]+-1024-1024\.(?:webp|jpg|jpeg|png)", zona):
        if u not in urls:
            urls.append(u)
    ficha["fotos"] = []
    for n, u in enumerate(urls[:12], 1):
        im = Image.open(io.BytesIO(pedir("https:" + u)))
        im = im.convert("RGBA")
        fondo = Image.new("RGBA", im.size, "white")
        fondo.alpha_composite(im)
        ruta = d / "fotos" / ("%02d.jpg" % n)
        fondo.convert("RGB").save(ruta, quality=95)
        ficha["fotos"].append({"archivo": "fotos/" + ruta.name, "ancho": im.width, "alto": im.height,
                               "chica": min(im.size) < 700})
    (d / "ficha.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(ficha, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "buscar":
        for x in buscar(" ".join(a[1:])):
            print(x["nombre"], "|", x["url"], "| OJO: " + x["revisar"] if "revisar" in x else "")
    elif len(a) == 3 and a[0] == "bajar":
        bajar(a[1], a[2])
    else:
        sys.exit(__doc__)
