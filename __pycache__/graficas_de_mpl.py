import matplotlib.pyplot as plt
import pandas as pd

# Datos
al = ["Alemania", 4, 2014, "Brasil"]
sp = ["España", 1, 2010, "Sudáfrica"]
bz = ["Brasil", 5, 2002, "Japón"]
it = ["Italia", 4, 2006, "Alemania"]
uk = ["Inglaterra", 1, 1966, "Inglaterra"]
uru = ["Uruguay", 2, 1950, "Brasil"]
arg = ["Argentina", 2, 1986, "México"]
fr = ["Francia", 2, 2018, "Rusia"]

# Lista de países
data = [sp, bz, it, al, uru, arg, fr, uk]

# Crear DataFrame
df = pd.DataFrame(data, columns=["Pais", "Copas", "Año", "Lugar_de_victoria"])

# Graficar
plt.figure(figsize=(10, 6))
plt.bar(df["Pais"], df["Copas"], color='skyblue')
plt.title("Copas del Mundo Ganadas por País")
plt.xlabel("País")
plt.ylabel("Número de Copas")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

#Gráfico de puntos
x=[1,2,3,4,5]
y=[1,6,35,69,140]
plt.bar(df["Pais"], df["Copas"])
plt.show()

#Scatterplot
x = list(range(len(df)))  # genera [0,1,2,3...]
y = df["Copas"]
plt.scatter(x, y)
plt.xticks(x, df["Pais"], rotation=45)
plt.title("Copas por País (Scatter)")
plt.xlabel("País")
plt.ylabel("Copas")
plt.tight_layout()
plt.show()
