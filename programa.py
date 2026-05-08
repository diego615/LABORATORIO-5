import numpy as np
import matplotlib.pyplot as plt
import cv2
imagen = cv2.imread('imagen1.jpg.jpg', 0)

plt.imshow(imagen, cmap='gray')
plt.title("Imagen en Escala de Grises")
plt.axis("off")
plt.show()

media = np.mean(imagen)
maximo = np.max(imagen)
minimo = np.min(imagen)

print("Media:", media)
print("Valor máximo:", maximo)
print("Valor mínimo:", minimo)
valores = [media, maximo, minimo]
etiquetas = ['Media', 'Máximo', 'Mínimo']

plt.bar(etiquetas, valores)
plt.title("Estadísticas Básicas de la Imagen")
plt.show()