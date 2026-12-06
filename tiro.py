import cv2
import json
import math
import os

imagen = "mesa_real.jpg"
datos = "resultados/bolas.json"

if not os.path.exists(imagen) or not os.path.exists(datos):
    print("Falta la imagen o el archivo de posiciones.")
    raise SystemExit

img = cv2.imread(imagen)

with open(datos) as f:
    bolas = json.load(f)

blancas = [b for b in bolas if b["tipo"] == "blanca"]
objetivos = [b for b in bolas if b["tipo"] == "bola"]

if not blancas or not objetivos:
    print("No encuentro la bola blanca o las bolas objetivo.")
    raise SystemExit

blanca = blancas[0]
x, y = blanca["x"], blanca["y"]

objetivo = min(
    objetivos,
    key=lambda b: math.hypot(b["x"]-x, b["y"]-y)
)

pockets = [
    (int(img.shape[1]*.1875), int(img.shape[0]*.215)),
    (int(img.shape[1]*.5), int(img.shape[0]*.195)),
    (int(img.shape[1]*.8125), int(img.shape[0]*.215)),
    (int(img.shape[1]*.1875), int(img.shape[0]*.94)),
    (int(img.shape[1]*.5), int(img.shape[0]*.94)),
    (int(img.shape[1]*.8125), int(img.shape[0]*.94))
]

pocket = min(
    pockets,
    key=lambda p: math.hypot(p[0]-objetivo["x"], p[1]-objetivo["y"])
)

cv2.line(img, (x,y), (objetivo["x"],objetivo["y"]), (0,255,0), 4)
cv2.line(img, (objetivo["x"],objetivo["y"]), pocket, (0,0,255), 4)
cv2.circle(img, pocket, 12, (255,0,0), 3)

os.makedirs("resultados", exist_ok=True)
cv2.imwrite("resultados/tiro_recomendado.jpg", img)

print("=== TIRO RECOMENDADO ===")
print("Bola objetivo:", objetivo["x"], objetivo["y"])
print("Dirección hacia el bolsillo:", pocket)
print("Imagen: resultados/tiro_recomendado.jpg")
