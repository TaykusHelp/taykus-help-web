"""
Agendas del equipo de Taykus: enlace corto con vista previa para cada persona.

Al publicar la web, le pregunta al Hub qué agendas de reservas están activas y,
para cada una, crea static/agenda/<nombre>/ con:
  - la imagen que sale al pegar el enlace en WhatsApp, Google Chat o un email (con su foto y su título),
  - una página que lleva directa a su agenda en el Hub (y al club, si el enlace viene de la ficha de un club).
Si el Hub no responde o una agenda falla, el resto de la web se publica igual.

Uso: python agendas.py --out dist --site https://taykushelp.github.io/taykus-help-web
"""
import argparse, base64, hashlib, html, io, json, re, sys, urllib.request
from pathlib import Path

# Enlace público del Hub (el mismo que usan los formularios de los clubes)
HUB = "https://script.google.com/macros/s/AKfycbyA9r0-sKjvKEFtWdtzKFRF31YUOO2O_oR0ljNt9EWP7sxyZPKGc4mrq8sRpHEgDKZ3/exec"
FUENTES = "https://github.com/google/fonts/raw/main/ofl/poppins/"
LOGO_ICONO = """<svg viewBox="205 297 72 90" role="img" aria-label="Taykus"><defs><linearGradient id="lg" x1="209.8" y1="339" x2="272" y2="339" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#18BBEA"/><stop offset="1" stop-color="#055AE2"/></linearGradient></defs><path fill="url(#lg)" d="M220.3,328.7l-6.2,31.3c-0.3,1.6,0.6,3.8,2,4.6l21.6,12.2c-0.1-0.3-0.3-0.6-0.3-0.9 L220.3,328.7z M245.3,376.1l20.5-11.6c1.3-0.8,2.2-2.9,1.9-4.6l-6-30.4L245.3,376.1z M260,321.9l-0.5-0.9l-15.3-18.2 c-0.9-1.2-1.9-1.8-3-1.8c-1.2,0-2.5,0.6-3.6,1.8l-15.2,18.2l-0.3,0.7c0.2,0.2,0.4,0.5,0.5,0.8l18.7,51.8l18.4-51.8 C259.8,322.2,259.9,322,260,321.9z M240.9,382c-1.5,0-3-0.3-4.1-0.9L214,368.3c-2.9-1.7-4.6-5.6-4.1-9.1l7.3-36.9 c0-0.2,0.1-0.4,0.2-0.5c0.2-0.4,0.4-0.9,0.6-1.3c0.2-0.6,0.5-1.2,0.7-1.7l15.7-18.8c1.9-2.2,4.4-3.5,7-3.3 c2.4,0.1,4.6,1.3,6.2,3.4l15.3,18.3l0.6,1c0.5,0.9,1.1,2,1.2,3.1l7.2,36.7c0.6,3.5-1.1,7.4-4,9.1l-22.7,12.9 C244,381.7,242.5,382,240.9,382z"/></svg>"""
LOGO_MARCA = """<svg class="wm" viewBox="138 422 210 36" aria-hidden="true" fill="#F4F8FC"><path d="M150.8,429.9h-10.6v-4.7h27v4.7h-10.6v25.4h-5.9V429.9z"/><path d="M194.5,448.3h-15.9l-3.1,7h-6.1l14.3-30.1h5.8l14.4,30.1h-6.2L194.5,448.3z M192.5,443.9l-6-13.2l-6,13.2 H192.5z"/><path d="M223.4,444.7v10.6h-5.9v-10.5l-12.5-19.6h6.3l9.3,14.7l9.4-14.7h5.8L223.4,444.7z"/><path d="M253.9,442.7l-5.1,4.9v7.7h-5.9v-30.1h5.9v15.4l15.8-15.4h6.6l-13.4,13.5l14.2,16.7h-6.9L253.9,442.7z"/><path d="M293,455.7c-4.4,0-7.8-1.2-10.3-3.5c-2.5-2.4-3.7-5.7-3.7-10.1v-17h5.9v16.8c0,5.9,2.7,8.9,8.1,8.9 c5.4,0,8.1-3,8.1-8.9v-16.8h5.8v17c0,4.4-1.2,7.7-3.7,10.1C300.8,454.6,297.4,455.7,293,455.7z"/><path d="M328.8,455.7c-2.5,0-4.8-0.3-7.1-1c-2.3-0.7-4.1-1.5-5.4-2.6l2-4.3c1.3,1,2.9,1.8,4.8,2.4 c1.9,0.6,3.8,0.9,5.7,0.9c2.4,0,4.1-0.4,5.3-1.1c1.2-0.7,1.8-1.7,1.8-2.8c0-0.9-0.3-1.6-1-2.1c-0.6-0.6-1.5-1-2.5-1.3 c-1-0.3-2.4-0.7-4.1-1.1c-2.4-0.5-4.4-1.1-5.9-1.6c-1.5-0.5-2.8-1.4-3.9-2.5c-1.1-1.2-1.6-2.8-1.6-4.7c0-1.7,0.5-3.2,1.4-4.5 c1-1.4,2.4-2.5,4.3-3.3c1.9-0.8,4.3-1.2,7.1-1.2c1.9,0,3.9,0.2,5.7,0.7c1.9,0.5,3.5,1.1,4.9,2l-1.9,4.3c-1.4-0.8-2.9-1.4-4.4-1.8 c-1.5-0.4-3-0.6-4.4-0.6c-2.3,0-4.1,0.4-5.2,1.1c-1.1,0.7-1.7,1.7-1.7,3c0,0.9,0.3,1.6,1,2.1c0.7,0.5,1.5,1,2.5,1.3 c1,0.3,2.4,0.7,4.1,1.1c2.4,0.5,4.3,1.1,5.8,1.6c1.5,0.5,2.8,1.4,3.9,2.5c1.1,1.1,1.6,2.7,1.6,4.6c0,1.7-0.5,3.2-1.5,4.5 c-0.9,1.3-2.4,2.4-4.3,3.2C333.9,455.3,331.6,455.7,328.8,455.7z"/></svg>"""


def descargar(url, tiempo=30):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Taykus agendas)"})
    with urllib.request.urlopen(req, timeout=tiempo) as r:
        return r.read()


def fuente(nombre, tam, cache={}):
    from PIL import ImageFont
    if nombre not in cache:
        try:
            cache[nombre] = descargar(FUENTES + "Poppins-" + nombre + ".ttf")
        except Exception as e:
            print("Fuente no disponible:", e, file=sys.stderr)
            cache[nombre] = None
    datos = cache[nombre]
    return ImageFont.truetype(io.BytesIO(datos), tam) if datos else ImageFont.load_default()


def svg_png(svg, alto):
    from PIL import Image
    import cairosvg
    if "xmlns=" not in svg:
        svg = svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
    png = cairosvg.svg2png(bytestring=svg.encode(), output_width=int(alto * vb[2] / vb[3]), output_height=alto)
    return Image.open(io.BytesIO(png)).convert("RGBA")


def leer_foto(foto):
    from PIL import Image
    if not foto:
        return None
    try:
        if foto.startswith("data:image"):
            datos = base64.b64decode(foto.split(",", 1)[1])
        elif foto.startswith("https://"):
            # Fotos de Google: se pide en buen tamaño
            datos = descargar(re.sub(r"=s\d+(-c)?$", "=s600-c", foto))
        else:
            return None
        return Image.open(io.BytesIO(datos)).convert("RGB")
    except Exception as e:
        print("Foto no disponible:", e, file=sys.stderr)
        return None


def imagen(nombre, titulo, foto):
    """Tarjeta de 1200 x 630: fondo azul marino con líneas de pista, foto en círculo, título y botón."""
    from PIL import Image, ImageDraw, ImageFilter
    W, H = 1200, 630
    bg = Image.new("RGB", (W, H), "#011733")
    grad = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(grad)
    for r in range(900, 0, -6):
        gd.ellipse([880 - r, 140 - r * 0.8, 880 + r, 140 + r * 0.8], fill=int(255 * (1 - r / 900)))
    bg = Image.composite(Image.new("RGB", (W, H), "#01336D"), bg, grad.filter(ImageFilter.GaussianBlur(40))).convert("RGBA")
    lineas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lineas)
    col = (24, 187, 234, 34)
    ld.rectangle([40, 40, W - 40, H - 40], outline=col, width=2)
    for x in (360, 840):
        ld.line([x, 40, x, H - 40], fill=col, width=2)
    bg.alpha_composite(lineas)
    # aro con degradado y foto (o iniciales)
    cx, cy, R, S = 262, 315, 165, 4
    aro = Image.new("RGBA", ((2 * R + 24) * S, (2 * R + 24) * S))
    ad = ImageDraw.Draw(aro)
    for i in range(aro.width):
        t = i / aro.width
        ad.line([i, 0, i, aro.height], fill=(int(24 - 19 * t), int(187 - 97 * t), int(234 - 8 * t), 255))
    m = Image.new("L", aro.size, 0)
    ImageDraw.Draw(m).ellipse([0, 0, aro.width - 1, aro.height - 1], fill=255)
    aro.putalpha(m)
    bg.alpha_composite(aro.resize((2 * R + 24, 2 * R + 24), Image.LANCZOS), (cx - R - 12, cy - R - 12))
    if foto is not None:
        s = min(foto.size)
        f = foto.crop(((foto.width - s) // 2, (foto.height - s) // 2, (foto.width + s) // 2, (foto.height + s) // 2))
    else:
        f = Image.new("RGB", (600, 600), "#0A4DB8")
        ini = "".join(p[0] for p in nombre.split()[:2]).upper() or "T"
        ImageDraw.Draw(f).text((300, 300), ini, font=fuente("Bold", 240), fill="white", anchor="mm")
    f = f.resize((2 * R * S, 2 * R * S), Image.LANCZOS).convert("RGBA")
    m2 = Image.new("L", f.size, 0)
    ImageDraw.Draw(m2).ellipse([0, 0, f.width - 1, f.height - 1], fill=255)
    f.putalpha(m2)
    bg.alpha_composite(f.resize((2 * R, 2 * R), Image.LANCZOS), (cx - R, cy - R))
    # textos
    d = ImageDraw.Draw(bg)
    x0 = 490
    d.text((x0, 168), "RESERVA UNA VIDEOLLAMADA", font=fuente("Bold", 23), fill="#18BBEA")
    # Título: en una línea si cabe; si es largo, en dos (y si aún no cabe, más pequeño)
    lineas, tam = [titulo], 68
    while True:
        ft = fuente("Bold", tam)
        if d.textlength(titulo, font=ft) <= 640:
            lineas = [titulo]
            break
        if tam <= 56:
            pal = titulo.split()
            mejor = None
            for i in range(1, len(pal)):
                a, b = " ".join(pal[:i]), " ".join(pal[i:])
                ancho = max(d.textlength(a, font=ft), d.textlength(b, font=ft))
                if mejor is None or ancho < mejor[0]:
                    mejor = (ancho, [a, b])
            if mejor and mejor[0] <= 640:
                lineas = mejor[1]
                break
        if tam <= 34:
            break
        tam -= 4
    ty = 200 if len(lineas) == 1 else 196
    for i, l in enumerate(lineas):
        d.text((x0, ty + i * int(tam * 1.12)), l, font=ft, fill="white")
    fr = fuente("Regular", 25)
    y = ty + len(lineas) * int(tam * 1.12) + 28 - int(tam * 0.12)
    d.text((x0, y), "Elige el día y la hora que mejor te vengan.", font=fr, fill="#B9CBE3")
    d.text((x0, y + 38), "Te llega la invitación con el enlace de Meet.", font=fr, fill="#B9CBE3")
    by = y + 110
    fb = fuente("Bold", 26)
    txt = "Reservar cita"
    tw = int(d.textlength(txt, font=fb))
    d.rounded_rectangle([x0, by, x0 + tw + 98, by + 66], radius=14, fill="#055AE2")
    d.text((x0 + 32, by + 33), txt, font=fb, fill="white", anchor="lm")
    ax, ay = x0 + 32 + tw + 16, by + 33
    d.line([ax, ay, ax + 20, ay], fill="white", width=4)
    d.polygon([(ax + 24, ay), (ax + 13, ay - 9), (ax + 13, ay + 9)], fill="white")
    try:
        icono, marca = svg_png(LOGO_ICONO, 70), svg_png(LOGO_MARCA, 26)
        bg.alpha_composite(icono, (W - 62 - icono.width - 12 - marca.width, H - 64 - icono.height))
        bg.alpha_composite(marca, (W - 62 - marca.width, H - 64 - icono.height // 2 - marca.height // 2))
    except Exception as e:
        print("Logo no disponible:", e, file=sys.stderr)
    out = io.BytesIO()
    bg.convert("RGB").save(out, "JPEG", quality=90, optimize=True, progressive=True)
    return out.getvalue()


def pagina(a, base, img):
    e = lambda s: html.escape(str(s), quote=True)
    destino = HUB + "?r=" + a["slug"]
    url = base + "/static/agenda/" + a["slug"] + "/"
    titulo = a["titulo"]
    desc = "Reserva una videollamada: elige el día y la hora que mejor te vengan y te llegará la invitación con el enlace de Meet."
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)} · Taykus</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Taykus">
<meta property="og:locale" content="es_ES">
<meta property="og:title" content="{e(titulo)} · Taykus">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{e(url + img)}">
<meta property="og:image:secure_url" content="{e(url + img)}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(titulo)}: reserva una videollamada">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(titulo)} · Taykus">
<meta name="twitter:image" content="{e(url + img)}">
<script>
  // Lleva a la agenda del Hub (con el club, si el enlace viene de la ficha de un club)
  var destino = {json.dumps(destino)};
  var c = new URLSearchParams(location.search).get("c");
  if (c && /^[A-Za-z0-9_.-]{{5,80}}$/.test(c)) destino += "&c=" + encodeURIComponent(c);
  location.replace(destino);
</script>
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#011733;color:#F4F8FC;font-family:Poppins,system-ui,-apple-system,"Segoe UI",sans-serif;text-align:center;padding:20px;box-sizing:border-box}}a{{color:#18BBEA;font-weight:600}}</style>
</head>
<body><p>Abriendo la agenda…<br><a href="{e(destino)}">Pulsa aquí si no se abre</a></p></body>
</html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="dist")
    ap.add_argument("--site", required=True, help="dirección de la web publicada, sin barra final")
    ap.add_argument("--datos", help="archivo JSON con las agendas (para probar sin el Hub)")
    a = ap.parse_args()
    base = a.site.rstrip("/")
    try:
        agendas = json.loads(Path(a.datos).read_text("utf-8") if a.datos else descargar(HUB + "?agendas=1", 60).decode("utf-8"))
    except Exception as e:
        print("No se han podido leer las agendas del Hub:", e, file=sys.stderr)
        return 0
    if not isinstance(agendas, list):
        print("El Hub no ha devuelto la lista de agendas.", file=sys.stderr)
        return 0
    hechas = 0
    for ag in agendas:
        try:
            slug = str(ag.get("slug", ""))
            if not re.fullmatch(r"[a-z0-9-]{1,30}", slug):
                continue
            ag = {"slug": slug, "nombre": str(ag.get("nombre", ""))[:80], "titulo": str(ag.get("titulo") or "Agenda")[:80], "foto": str(ag.get("foto", ""))}
            jpg = imagen(ag["nombre"], ag["titulo"], leer_foto(ag["foto"]))
            # El nombre de la imagen cambia cuando cambia la imagen, para que las apps no enseñen la antigua
            img = "agenda-" + hashlib.sha1(jpg).hexdigest()[:10] + ".jpg"
            carpeta = Path(a.out) / "static" / "agenda" / slug
            carpeta.mkdir(parents=True, exist_ok=True)
            (carpeta / img).write_bytes(jpg)
            (carpeta / "index.html").write_text(pagina(ag, base, img), "utf-8")
            hechas += 1
        except Exception as e:
            print("Agenda", ag.get("slug"), "no se ha podido crear:", e, file=sys.stderr)
    print(f"Agendas publicadas: {hechas}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
