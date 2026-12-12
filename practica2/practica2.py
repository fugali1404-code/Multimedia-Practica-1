from PySide6.QtWidgets import QDialog, QFileDialog, QInputDialog
from PySide6 import QtWidgets
from practica2_ui import Ui_Dialog
from pygame import mixer
import sys
import os


class Ventana(QDialog, Ui_Dialog):

    def __init__(self):
        QDialog.__init__(self)
        self.setupUi(self)

        self.setStyleSheet("""
            * {
                font-family: "Century Gothic";
                font-size: 10pt;
            }
            QLabel#lblTitulo {
                background-color: rgb(85, 0, 0);
                color: white;
                font-size: 15pt;
                font-weight: bold;
            }
        """)

        # Iniciar mixer
        mixer.init()
        mixer.music.set_volume(0.7)

        # Listas para canciones y playlists
        self.biblioteca = []
        self.playlists = {"Todas": self.biblioteca}
        self.lista_actual = self.biblioteca
        self.indice_actual = -1

        self.listPlaylists.addItem("Todas")
        self.listPlaylists.setCurrentRow(0)

        # Configurar slider de volumen
        self.sliderVolumen.setMinimum(0)
        self.sliderVolumen.setMaximum(100)
        self.sliderVolumen.setValue(70)
        self.valorVolumen.setNum(70)

        # Conectar botones principales
        self.btnReproducir.clicked.connect(self.reproducir)
        self.btnPausar.clicked.connect(self.pausar)
        self.btnDetener.clicked.connect(self.detener)
        self.btnAnterior.clicked.connect(self.anterior)
        self.btnSiguiente.clicked.connect(self.siguiente)
        self.sliderVolumen.valueChanged.connect(self.cambiar_volumen)

        # Conectar botones de biblioteca y playlists
        self.btnAgregarCancion.clicked.connect(self.agregar_cancion)
        self.btnEliminarCancion.clicked.connect(self.eliminar_cancion)
        self.btnCrearPlaylist.clicked.connect(self.crear_playlist)
        self.btnAgregarAPlaylist.clicked.connect(self.agregar_a_playlist)
        self.btnEliminarPlaylist.clicked.connect(self.eliminar_playlist)
        self.listPlaylists.itemClicked.connect(self.seleccionar_playlist)

    # Reproducir y volumen
    def reproducir(self):
        fila = self.listBiblioteca.currentRow()
        if fila >= 0:
            self.indice_actual = fila
            ruta = self.lista_actual[fila]
            mixer.music.load(ruta)
            mixer.music.play()
            self.lblCancion.setText(os.path.basename(ruta))
    def detener(self):
        mixer.music.stop()
        self.lblCancion.setText("La cancion esta detenida")

    def siguiente(self):
        if len(self.lista_actual) > 0:
            self.indice_actual += 1

        if self.indice_actual >= len(self.lista_actual):
            self.indice_actual = 0
            self.listBiblioteca.setCurrentRow(self.indice_actual)
            self.reproducir()

    def cambiar_volumen(self, valor):
        mixer.music.set_volume(valor / 100.0)
        self.valorVolumen.setNum(valor)

    # Biblioteca
    def agregar_cancion(self):
        archivos, _ = QFileDialog.getOpenFileNames(
            self, "Seleccionar audio", "", "Audio (*.mp3 *.wav *.ogg)"
        )
        for ruta in archivos:
            if ruta not in self.biblioteca:
                self.biblioteca.append(ruta)
        self.mostrar_canciones(self.biblioteca)

    def eliminar_cancion(self):
        fila = self.listBiblioteca.currentRow()
        if fila >= 0:
            self.lista_actual.pop(fila)
            self.mostrar_canciones(self.lista_actual)

    def mostrar_canciones(self, lista):
        self.lista_actual = lista
        self.listBiblioteca.clear()
        for ruta in lista:
            self.listBiblioteca.addItem(os.path.basename(ruta))

    # Playlists
    def crear_playlist(self):
        nombre, ok = QInputDialog.getText(self, "Playlist", "Nombre:")
        if ok and nombre and nombre not in self.playlists:
            self.playlists[nombre] = []
            self.listPlaylists.addItem(nombre)
            self.listPlaylists.setCurrentRow(self.listPlaylists.count() - 1)

    def agregar_a_playlist(self):
        fila = self.listBiblioteca.currentRow()
        if fila < 0:
            self.lblCancion.setText("Primero selecciona una canción")
            return

        ruta = self.lista_actual[fila]
        item = self.listPlaylists.currentItem()
        nombres = [p for p in self.playlists.keys() if p != "Todas"]

        if not nombres:
            self.lblCancion.setText("Primero crea una playlist")
            return

        if item and item.text() != "Todas":
            destino = item.text()
        else:
            # elegir playlist ya creada
            destino, ok = QInputDialog.getItem(
                self, "Agregar a playlist", "Elige la playlist:", nombres, 0, False
            )
            if not ok:
                return

        if ruta not in self.playlists[destino]:
            self.playlists[destino].append(ruta)
            self.lblCancion.setText(f"Agregada a: {destino}")


    def eliminar_playlist(self):
        fila = self.listPlaylists.currentRow()
        if fila > 0:
            nombre = self.listPlaylists.currentItem().text()
            del self.playlists[nombre]
            self.listPlaylists.takeItem(fila)
            self.mostrar_canciones(self.biblioteca)

    def seleccionar_playlist(self, item):
        self.mostrar_canciones(self.playlists[item.text()])



if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = Ventana()
    window.show()
    sys.exit(app.exec())
