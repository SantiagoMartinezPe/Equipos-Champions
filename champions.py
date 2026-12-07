import numpy as np
import matplotlib
matplotlib.use("Agg")  # permite guardar la imagen sin abrir ventana
import matplotlib.pyplot as plt

# 1. Leer el archivo con NumPy
# Columnas de texto: equipo (0) y pais (1)
textos = np.genfromtxt("equiposChampions.csv", delimiter=",", skip_header=1,
                       usecols=(0, 1), dtype=str, encoding="utf-8")
# Columnas numericas: ganados, empatados, perdidos, goles_favor, goles_contra
datos = np.genfromtxt("equiposChampions.csv", delimiter=",", skip_header=1,
                      usecols=(2, 3, 4, 5, 6), dtype=int, encoding="utf-8")

equipos = textos[:, 0]
paises = textos[:, 1]

ganados = datos[:, 0]
empatados = datos[:, 1]
perdidos = datos[:, 2]
goles_favor = datos[:, 3]
goles_contra = datos[:, 4]

# 2. Puntos: 3 por ganado, 1 por empatado, 0 por perdido
puntos = ganados * 3 + empatados * 1 + perdidos * 0

# 3. Diferencia de goles
diferencia = goles_favor - goles_contra

# 4. Guardar tabla_posiciones.csv
with open("tabla_posiciones.csv", "w", encoding="utf-8") as f:
    f.write("equipo,puntos,diferencia_goles\n")
    for i in range(len(equipos)):
        f.write(f"{equipos[i]},{puntos[i]},{diferencia[i]}\n")

# 5. Grafica de barras de puntos (ordenada de mayor a menor)
orden = np.argsort(-puntos, kind="stable")
plt.figure(figsize=(12, 7))
plt.bar(equipos[orden], puntos[orden], color="steelblue")
plt.title("Puntos obtenidos por equipo - Champions League")
plt.xlabel("Equipo")
plt.ylabel("Puntos")
plt.xticks(rotation=60, ha="right")
plt.tight_layout()
plt.savefig("grafica_puntos.png", dpi=150)

print("Archivos generados: tabla_posiciones.csv y grafica_puntos.png")
