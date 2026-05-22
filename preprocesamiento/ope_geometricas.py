import cv2

def zoom(roi):
    zoom_vecino = cv2.resize(roi, None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST)
    zoom_lineal = cv2.resize(roi, None, fx=4, fy=4, interpolation=cv2.INTER_LINEAR)
    zoom_cubico = cv2.resize(roi, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)

    return (zoom_vecino, zoom_lineal, zoom_cubico)

def alargamiento(imagen):
    imagen_alargada_x = cv2.resize(
        imagen,
        None,
        fx=2.0,
        fy=1.0,
        interpolation=cv2.INTER_LINEAR
    )
    imagen_alargada_y = cv2.resize(
        imagen,
        None,
        fx=1.0,
        fy=2.0,
        interpolation=cv2.INTER_LINEAR
    )
        
    return imagen_alargada_x, imagen_alargada_y
    
def encogimiento(imagen):
    imagen_encogida = cv2.resize(
        imagen,
        None,
        fx=0.5,
        fy=0.5,
        interpolation=cv2.INTER_AREA
    )
    return imagen_encogida

def rotacion(imagen, angulo_):
    alto, ancho = imagen.shape[:2]
    centro = (ancho // 2, alto // 2)

    angulo = angulo_
    escala = 1.0

    matriz_rotacion = cv2.getRotationMatrix2D(centro, angulo, escala)

    rotada = cv2.warpAffine(
        imagen,
        matriz_rotacion,
        (ancho, alto),
        borderValue=(255, 255, 255)
    )
    return rotada