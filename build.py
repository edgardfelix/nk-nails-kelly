import base64, io, json, re
from PIL import Image, ImageEnhance

SRC = "assets-src"

def data_uri(name, max_w=900, q=76):
    im = Image.open(f"{SRC}/{name}.jpg").convert("RGB")
    im = ImageEnhance.Brightness(im).enhance(1.04)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    im = ImageEnhance.Color(im).enhance(1.06)
    im = ImageEnhance.Sharpness(im).enhance(1.3)
    if im.width > max_w:
        im = im.resize((max_w, int(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

gal = [
    ("almendra-cateye", "Uñas almendradas con francesa y ojo de gato plateado", "Almendra · Ojo de gato"),
    ("francesa-hojas", "Francesa reinventada con tonos nude y hojas de colores", "Francesa · Nude"),
    ("francesa-flores", "Francesa delicada con flores en tonos nude", "Francesa · Flores"),
    ("pastel-flores", "Tonos pastel con flores y brillo azul", "Pastel · Brillo"),
    ("cortas", "Uñas cortas con flores blancas decoradas", "Cortas · Nail art"),
    ("rojo-dorado", "Rojo pasión con destello dorado", "Rojo · Dorado"),
    ("rosa-dorado", "Rosa delicado con brillo dorado", "Rosa · Elegante"),
    ("francesa-corazones", "Francesa blanca con corazoncitos rosas", "Francesa · Corazones"),
    ("amarillo-dorado", "Amarillo luminoso con detalles dorados", "Amarillo · Luz"),
    ("navidad", "Diseño navideño en tonos nude y dorados", "Temporada · Navidad"),
]

html = open("template.html", encoding="utf-8").read()
for name in set(re.findall(r"\{\{img:([\w-]+)\}\}", html)):
    html = html.replace("{{img:%s}}" % name, data_uri(name))
galeria = [{"src": data_uri(n, 640, 72), "alt": a, "cap": c} for n, a, c in gal]
html = html.replace("{{galeria}}", json.dumps(galeria))
open("index.html", "w", encoding="utf-8").write(html)
print("index.html", len(html))
