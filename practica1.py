
from PySide6.QtWidgets import QDialog
from PySide6.QtGui import QPixmap, QImage
from PySide6 import QtWidgets
from practica1_ui import Ui_Dialog
from PySide6.QtWidgets import QStyle

import cv2 as cv
import numpy as np
import sys


# Kernel para desenfoque Gaussiano
KERNEL_BLUR = np.array([
    [1, 4, 6, 4, 1],
    [4, 16, 24, 16, 4],
    [6, 24, 36, 24, 6],
    [4, 16, 24, 16, 4],
    [1, 4, 6, 4, 1]
], dtype=np.float32) / 256.0


# Kernel para nitidez 
KERNEL_SHARP = -np.array([
    [1, 4, 6, 4, 1],
    [4, 16, 24, 16, 4],
    [6, 24, -476, 24, 6],
    [4, 16, 24, 16, 4],
    [1, 4, 6, 4, 1]
], dtype=np.float32) / 256.0


class Ventana(QDialog, Ui_Dialog):

    def __init__(self):
        QDialog.__init__(self)
        self.setupUi(self)

        self.botonRestablecer.setIcon(
            self.style().standardIcon(
                QStyle.StandardPixmap.SP_BrowserReload
            )
        )

        # Cargar imagen
        self.img = cv.imread("pedropedro.png")


        if self.img is None:
            raise FileNotFoundError(
                "No se encontró la imagen pedropedro.png"
            )

        # Guardar una copia de la imagen original
        self.imagen_original = self.img.copy()

        # Estado del negativo
        self.negativo_activo = False

        # Configurar imagen
        self.imagenPedro.setStyleSheet(
            "background-color: transparent;"
        )
        self.imagenPedro.setScaledContents(True)

        # Configurar sliders
        self.sliderDesenfoque.setMinimum(0)
        self.sliderDesenfoque.setMaximum(10)
        self.sliderDesenfoque.setValue(0)

        self.sliderNitidez.setMinimum(0)
        self.sliderNitidez.setMaximum(10)
        self.sliderNitidez.setValue(0)

        # Mostrar valores iniciales
        self.valorDesenfoque.setNum(0)
        self.valorNitidez.setNum(0)

        # Conectar botones de transformación
        self.botonDer.clicked.connect(self.girar_derecha)
        self.botonIzq.clicked.connect(self.girar_izquierda)
        self.botonVert.clicked.connect(self.espejo_vertical)
        self.botonHor.clicked.connect(self.espejo_horizontal)

        self.botonRestablecer.clicked.connect(self.restablecer_imagen)

        # Conectar botón de negativo
        self.botonNegativo.setCheckable(True)
        self.botonNegativo.toggled.connect(
            self.cambiar_negativo
        )

        # Conectar sliders
        self.sliderDesenfoque.valueChanged.connect(
            self.cambiar_desenfoque
        )
        self.sliderNitidez.valueChanged.connect(
            self.cambiar_nitidez
        )

        # Mostrar imagen inicial
        self.mostrar_imagen()

   
    # TRANSFORMACIONES GEOMÉTRICAS
    def girar_derecha(self):
        self.img = cv.rotate(
            self.img,
            cv.ROTATE_90_CLOCKWISE
        )
        self.mostrar_imagen()

    def girar_izquierda(self):
        self.img = cv.rotate(
            self.img,
            cv.ROTATE_90_COUNTERCLOCKWISE
        )
        self.mostrar_imagen()

    def espejo_vertical(self):
        self.img = cv.flip(self.img, 0)
        self.mostrar_imagen()

    def espejo_horizontal(self):
        self.img = cv.flip(self.img, 1)
        self.mostrar_imagen()


    # EFECTOS DE IMAGEN
    def cambiar_negativo(self, activado):
        self.negativo_activo = activado
        self.mostrar_imagen()

   
    def cambiar_desenfoque(self, valor):
        self.valorDesenfoque.setNum(valor)
        self.mostrar_imagen()

    def cambiar_nitidez(self, valor):
        self.valorNitidez.setNum(valor)
        self.mostrar_imagen()
        
    
    # APLICAR LOS EFECTOS SEGÚN LOS SLIDERS
    def aplicar_efectos(self):

        resultado = self.img.copy()

        # DESENFOQUE
        intensidad_blur = self.sliderDesenfoque.value()

        for _ in range(intensidad_blur):

            resultado = cv.filter2D(
                resultado.astype(np.float32),
                cv.CV_32F,
                KERNEL_BLUR
            )

            resultado = np.clip(
                resultado, 0, 255
            ).astype(np.uint8)

        # NITIDEZ
        intensidad_sharp = self.sliderNitidez.value()

        for _ in range(intensidad_sharp):

            resultado = cv.filter2D(
                resultado.astype(np.float32),
                cv.CV_32F,
                KERNEL_SHARP
            )

            resultado = np.clip(
                resultado, 0, 255
            ).astype(np.uint8)

        # NEGATIVO
        if self.negativo_activo:
            resultado = cv.bitwise_not(resultado)

        return resultado


    # RESTABLECER IMAGEN
    def restablecer_imagen(self):

        # Recuperar la imagen original
        self.img = self.imagen_original.copy()

        # Regresar los sliders a cero
        self.sliderDesenfoque.setValue(0)
        self.sliderNitidez.setValue(0)

        # Desactivar el negativo
        self.botonNegativo.setChecked(False)
        self.negativo_activo = False

        # Actualizar los valores mostrados
        self.valorDesenfoque.setNum(0)
        self.valorNitidez.setNum(0)

        # Mostrar la imagen original
        self.mostrar_imagen()


    # MOSTRAR IMAGEN
    def mostrar_imagen(self):
        
        imagen_resultante = self.aplicar_efectos()
    
    
        pixmap = self.convert_cv_qt(imagen_resultante)
    
        self.imagenPedro.setPixmap(pixmap)

    
    # CONVERTIR OPENCV A QT
    def convert_cv_qt(self, cv_img):
        rgb_image = cv.cvtColor(
            cv_img,
            cv.COLOR_BGR2RGB
        )

        h, w, ch = rgb_image.shape
        bytes_per_line = ch * w

        converted_image = QImage(
            rgb_image.data,
            w,
            h,
            bytes_per_line,
            QImage.Format.Format_RGB888
        )

        return QPixmap.fromImage(
            converted_image.copy()
        )


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = Ventana()
    window.show()
    sys.exit(app.exec())
