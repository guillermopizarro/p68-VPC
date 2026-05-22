import cv2
import matplotlib.pyplot as plt
import os

def mostrar(titulo, imagen):
    """
    Muestra una imagen usando matplotlib.
    OpenCV carga en BGR, por eso se convierte a RGB.
    """
    if len(imagen.shape) == 3:
        imagen_rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)
        plt.imshow(imagen_rgb)
    else:
        plt.imshow(imagen, cmap="gray", vmin=0, vmax=255)

    plt.title(titulo)
    plt.axis("off")
    plt.show()

def guardar(nombre_archivo, imagen):
    os.makedirs("resultados", exist_ok=True)
    ruta = os.path.join("resultados", nombre_archivo)
    cv2.imwrite(ruta, imagen)
