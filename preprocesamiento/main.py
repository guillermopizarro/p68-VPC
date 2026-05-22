import numpy as np
from utils import *
from ope_geometricas import *

# Cargar imagen principal
imagen = cv2.imread("imagenes/gargantua.tif")

if imagen is None:
    raise FileNotFoundError("No se pudo cargar imagenes/imagen1.jpg")

#mostrar("Imagen original", imagen)

# Coordenadas del ROI
x = 1200
y = 80
w = 500
h = 500

roi = imagen[y:y+h, x:x+w]

imagen_con_roi = imagen.copy()
cv2.rectangle(imagen_con_roi, (x, y), (x+w, y+h), (0, 255, 0), 3)

#mostrar("ROI seleccionado", imagen_con_roi)
#mostrar("ROI extraído", roi)

#guardar("01_roi_extraido.jpg", roi)

# Ejemplo del zoom

#zoom_vecino, zoom_lineal, zoom_cubico = zoom(roi)

#mostrar("Zoom - Vecino más cercano", zoom_vecino)
#mostrar("Zoom - Interpolación lineal", zoom_lineal)
#mostrar("Zoom - Interpolación cúbica", zoom_cubico)

#imagen_alargada_x, imagen_alargada_y = alargamiento(imagen)

#mostrar("Alargamiento horizontal", imagen_alargada_x)
#mostrar("Alargamiento vertical", imagen_alargada_y)

#imagen_encogida = encogimiento(imagen)

#mostrar("Encogimiento", imagen_encogida)

imagen_rotada = rotacion(imagen, 30)

mostrar("Rotación", imagen_rotada)
