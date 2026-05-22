import cv2

def zoom(roi):
    zoom_vecino = cv2.resize(roi, None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST)
    zoom_lineal = cv2.resize(roi, None, fx=4, fy=4, interpolation=cv2.INTER_LINEAR)
    zoom_cubico = cv2.resize(roi, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)

    return (zoom_vecino, zoom_lineal, zoom_cubico)