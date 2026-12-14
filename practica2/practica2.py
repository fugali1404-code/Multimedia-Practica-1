
from PySide6.QtWidgets import QDialog, QFileDialog, QInputDialog
from PySide6 import QtWidgets
from practica2_ui import Ui_Dialog
from PySide6.QtGui import QFont
from pygame import mixer
import sys
import os
import shutil


class Ventana(QDialog, Ui_Dialog):

    def __init__(self):
        QDialog.__init__(self)
        self.setupUi(self)

        

        self.setStyleSheet("""
            QLabel {
                font-family: "Century Gothic";
                font-size: 10pt;
            }

            QPushButton {
                font-family: "Century Gothic";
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

        # Estado de reproduccion
        self.esta_pausada = False

        # Carpeta donde se almacenan las canciones
        self.carpeta_musica = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "musica"
        )

        os.makedirs(self.carpeta_musica, exist_ok=True)

        # Inicializar biblioteca y playlists
        self.biblioteca = []
        self.playlists = {"Todas": self.biblioteca}
        self.lista_actual = self.biblioteca
        self.indice_actual = -1

        # Limpiar y agregar Todas una sola vez
        self.listPlaylists.clear()
        self.listPlaylists.addItem("Todas")
        self.listPlaylists.setCurrentRow(0)

        # Cargar canciones al iniciar
        self.cargar_canciones_iniciales()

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

        

        self.sliderVolumen.valueChanged.connect(
            self.cambiar_volumen
        )

        # Conectar botones de biblioteca
        self.btnAgregarCancion.clicked.connect(
            self.agregar_cancion
        )
        self.btnEliminarCancion.clicked.connect(
            self.eliminar_cancion
        )

        # Conectar botones de playlists
        self.btnCrearPlaylist.clicked.connect(
            self.crear_playlist
        )
        self.btnAgregarAPlaylist.clicked.connect(
            self.agregar_a_playlist
        )
        self.btnEliminarPlaylist.clicked.connect(
            self.eliminar_playlist
        )

        self.listPlaylists.itemClicked.connect(
            self.seleccionar_playlist
        )

    # ---------------- CARGAR CANCIONES ----------------

    def cargar_canciones_iniciales(self):

        extensiones = (".mp3", ".wav", ".ogg")

        for archivo in sorted(os.listdir(self.carpeta_musica)):

            if archivo.lower().endswith(extensiones):

                ruta = os.path.join(
                    self.carpeta_musica,
                    archivo
                )

                self.biblioteca.append(ruta)

        self.mostrar_canciones(self.biblioteca)

    # ---------------- REPRODUCCION ----------------

    def reproducir(self):
        fila = self.listBiblioteca.currentRow()
        if fila >= 0:
            self.indice_actual = fila
            ruta = self.lista_actual[fila]
            mixer.music.load(ruta)
            mixer.music.play()
            self.lblCancion.setText(os.path.basename(ruta))

    def pausar(self):

        if not self.esta_pausada:

            if mixer.music.get_busy():
                mixer.music.pause()
                self.esta_pausada = True

        else:

            mixer.music.unpause()
            self.esta_pausada = False

    def detener(self):

        mixer.music.stop()

        self.lblCancion.setText("La cancion esta detenida")

    def anterior(self):

        if not self.lista_actual:
            return

        if self.indice_actual == -1:
            self.indice_actual = 0
        else:
            self.indice_actual -= 1

        if self.indice_actual < 0:
            self.indice_actual = len(self.lista_actual) - 1

        self.listBiblioteca.setCurrentRow(
            self.indice_actual
        )

        self.reproducir()

    def siguiente(self):

        if not self.lista_actual:
            return

        self.indice_actual += 1

        if self.indice_actual >= len(self.lista_actual):
            self.indice_actual = 0

        self.listBiblioteca.setCurrentRow(
            self.indice_actual
        )

        self.reproducir()

    def cambiar_volumen(self, valor):

        mixer.music.set_volume(valor / 100.0)
        self.valorVolumen.setNum(valor)

    # ---------------- BIBLIOTECA ----------------

    def agregar_cancion(self):

        archivos, _ = QFileDialog.getOpenFileNames(
            self,
            "Seleccionar audio",
            "",
            "Audio (*.mp3 *.wav *.ogg)"
        )

        for ruta in archivos:

            nombre = os.path.basename(ruta)

            destino = os.path.join(
                self.carpeta_musica,
                nombre
            )

            # Evitar copiar el archivo sobre si mismo
            if os.path.abspath(ruta) == os.path.abspath(destino):
                continue

            # Evitar nombres repetidos
            nombre_base, extension = os.path.splitext(nombre)
            contador = 1

            while os.path.exists(destino):

                nuevo_nombre = (
                    f"{nombre_base}_{contador}{extension}"
                )

                destino = os.path.join(
                    self.carpeta_musica,
                    nuevo_nombre
                )

                contador += 1

            # Copiar cancion a la carpeta musica
            shutil.copy2(ruta, destino)

            # Agregar a la biblioteca
            self.biblioteca.append(destino)

        # Actualizar si se esta visualizando Todas
        if self.lista_actual is self.biblioteca:
            self.mostrar_canciones(self.biblioteca)

    def eliminar_cancion(self):

        fila = self.listBiblioteca.currentRow()

        if fila < 0 or fila >= len(self.lista_actual):
            return

        ruta = self.lista_actual[fila]

        # Detener reproduccion si es la cancion actual
        if self.indice_actual == fila:

            mixer.music.stop()
            self.esta_pausada = False

            self.lblCancion.setText(
                "Cancion eliminada de la lista"
            )

            self.indice_actual = -1

        # Eliminar de la biblioteca
        if ruta in self.biblioteca:
            self.biblioteca.remove(ruta)

        # Eliminar de todas las playlists
        for playlist in self.playlists.values():

            if ruta in playlist:
                playlist.remove(ruta)

        # Actualizar la lista actual
        self.mostrar_canciones(self.lista_actual)

    def mostrar_canciones(self, lista):

        self.lista_actual = lista
        self.listBiblioteca.clear()

        for ruta in lista:

            self.listBiblioteca.addItem(
                os.path.basename(ruta)
            )

        self.indice_actual = -1

    # ---------------- PLAYLISTS ----------------

    def crear_playlist(self):

        nombre, ok = QInputDialog.getText(
            self,
            "Playlist",
            "Nombre:"
        )

        nombre = nombre.strip()

        if not ok or not nombre:
            return

        if nombre.lower() == "todas":
            self.lblCancion.setText(
                "Ese nombre esta reservado"
            )
            return

        if nombre in self.playlists:
            self.lblCancion.setText(
                "Ya existe una playlist con ese nombre"
            )
            return

        self.playlists[nombre] = []

        self.listPlaylists.addItem(nombre)

        self.listPlaylists.setCurrentRow(
            self.listPlaylists.count() - 1
        )

        self.mostrar_canciones(
            self.playlists[nombre]
        )

    def agregar_a_playlist(self):

        fila = self.listBiblioteca.currentRow()

        if fila < 0 or fila >= len(self.lista_actual):

            self.lblCancion.setText(
                "Primero selecciona una cancion"
            )
            return

        ruta = self.lista_actual[fila]

        nombres = [
            nombre for nombre in self.playlists
            if nombre != "Todas"
        ]

        if not nombres:

            self.lblCancion.setText(
                "Primero crea una playlist"
            )
            return

        item = self.listPlaylists.currentItem()

        if item and item.text() != "Todas":

            destino = item.text()

        else:

            destino, ok = QInputDialog.getItem(
                self,
                "Agregar a playlist",
                "Elige la playlist:",
                nombres,
                0,
                False
            )

            if not ok:
                return

        if ruta not in self.playlists[destino]:

            self.playlists[destino].append(ruta)

            self.lblCancion.setText(
                f"Agregada a: {destino}"
            )

        else:

            self.lblCancion.setText(
                "La cancion ya esta en la playlist"
            )

    def eliminar_playlist(self):

        fila = self.listPlaylists.currentRow()

        # No permitir eliminar Todas
        if fila <= 0:
            return

        item = self.listPlaylists.currentItem()

        if item is None:
            return

        nombre = item.text()

        # Detener reproduccion
        if self.lista_actual is self.playlists[nombre]:

            mixer.music.stop()
            self.esta_pausada = False
            self.indice_actual = -1

        # Eliminar playlist
        del self.playlists[nombre]

        self.listPlaylists.takeItem(fila)

        # Regresar a Todas
        self.listPlaylists.setCurrentRow(0)

        self.mostrar_canciones(
            self.biblioteca
        )

        self.lblCancion.setText(
            "Biblioteca completa"
        )

    def seleccionar_playlist(self, item):

        nombre = item.text()

        if nombre not in self.playlists:
            return

        mixer.music.stop()
        self.esta_pausada = False
        self.indice_actual = -1

        # Mostrar canciones de la playlist seleccionada
        self.mostrar_canciones(
            self.playlists[nombre]
        )

        if nombre == "Todas":

            self.lblCancion.setText(
                "Biblioteca completa"
            )

        else:

            self.lblCancion.setText(
                f"Playlist: {nombre}"
            )


if __name__ == "__main__":

    app = QtWidgets.QApplication(sys.argv)

    window = Ventana()
    window.show()

    sys.exit(app.exec())
