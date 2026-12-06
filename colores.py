from PIL import Image
import colorsys
import json

archivo = "mesa_real.jpg"
img = Image.open(archivo).convert("RGB")

ancho, alto = img.size
pix = img.load()

resultados = {
    "blanca": 0,
    "amarilla": 0,
    "roja": 0,
    "azul": 0,
    "verde": 0,
    "naranja": 0,
    "morado": 0,
    "negra": 0
}

for y in range(0, alto, 4):
    for x in range(0, ancho, 4):
        r, g, b = pix[x, y]
        h, s, v = colorsys.rgb_to_hsv(
            r / 255, g / 255, b / 255
        )

        if v < 0.20:
            resultados["negra"] += 1
        elif s < 0.18 and v > 0.78:
            resultados["blanca"] += 1
        elif h < 0.08 or h > 0.95:
            resultados["roja"] += 1
        elif 0.10 < h < 0.18 and s > 0.4:
            resultados["amarilla"] += 1
        elif 0.50 < h < 0.70:
            resultados["azul"] += 1
        elif 0.20 < h < 0.45:
            resultados["verde"] += 1
        elif 0.05 < h < 0.10:
            resultados["naranja"] += 1
        elif 0.70 < h < 0.90:
            resultados["morado"] += 1

print("\n=== POOL ASSISTANT ===")
print("ANALISIS DE COLORES\n")

for color, cantidad in resultados.items():
    print(color.upper(), ":", cantidad)

with open("resultados/colores.json", "w") as f:
    json.dump(resultados, f, indent=4)

print("\nANALISIS TERMINADO")
