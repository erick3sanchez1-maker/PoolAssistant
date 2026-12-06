import cv2
import os
import json

print("=== POOL ASSISTANT ===")

archivos = ["mesa_real.jpg", "mesa_rea_.JP8", "mesa.png"]
archivo = next((a for a in archivos if os.path.exists(a)), None)

if archivo is None:
    print("ERROR: No encuentro la imagen de la mesa.")
    raise SystemExit

img = cv2.imread(archivo)
if img is None:
    print("ERROR: No pude abrir la imagen.")
    raise SystemExit

alto, ancho = img.shape[:2]
gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

escala = ancho / 1600
resultados = []

# Detectar las bolas agrupadas en el triángulo
x1, x2 = int(ancho * 0.644), int(ancho * 0.731)
y1, y2 = int(alto * 0.479), int(alto * 0.674)

zona = gris[y1:y2, x1:x2]

circulos = cv2.HoughCircles(
    zona, cv2.HOUGH_GRADIENT,
    dp=1.1, minDist=20*escala,
    param1=70, param2=24,
    minRadius=int(10*escala),
    maxRadius=int(21*escala)
)

if circulos is not None:
    for x, y, r in circulos[0]:
        cx, cy = int(x+x1), int(y+y1)
        resultados.append({
            "tipo": "bola",
            "x": cx,
            "y": cy,
            "radio": int(r)
        })
        cv2.circle(img, (cx, cy), int(r), (0,255,0), 2)
        cv2.circle(img, (cx, cy), 3, (0,0,255), -1)

# Detectar la bola blanca
x1, x2 = int(ancho*0.18), int(ancho*0.62)
y1, y2 = int(alto*0.28), int(alto*0.90)

zona = gris[y1:y2, x1:x2]

blanca = cv2.HoughCircles(
    zona, cv2.HOUGH_GRADIENT,
    dp=1.1, minDist=20*escala,
    param1=70, param2=24,
    minRadius=int(10*escala),
    maxRadius=int(21*escala)
)

if blanca is not None:
    hsv = cv2.cvtColor(cv2.imread(archivo), cv2.COLOR_BGR2HSV)
    for x, y, r in blanca[0]:
        cx, cy = int(x+x1), int(y+y1)
        h, s, v = hsv[cy, cx]
        if s < 100 and v > 130:
            resultados.append({
                "tipo": "blanca",
                "x": cx,
                "y": cy,
                "radio": int(r)
            })
            cv2.circle(img, (cx, cy), int(r), (255,255,255), 3)

os.makedirs("resultados", exist_ok=True)

cv2.imwrite("resultados/pool_detectado.jpg", img)

with open("resultados/bolas.json", "w") as f:
    json.dump(resultados, f, indent=4)

print("Imagen analizada:", archivo)
print("Bolas del triangulo:", sum(1 for b in resultados if b["tipo"] == "bola"))
print("Bola blanca:", sum(1 for b in resultados if b["tipo"] == "blanca"))
print("Imagen: resultados/pool_detectado.jpg")
print("=== ANALISIS TERMINADO ===")
