# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'practica2.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QGroupBox, QLabel,
    QListWidget, QListWidgetItem, QPushButton, QSizePolicy,
    QSlider, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(950, 480)
        self.lblTitulo = QLabel(Dialog)
        self.lblTitulo.setObjectName(u"lblTitulo")
        self.lblTitulo.setGeometry(QRect(50, 20, 850, 70))
        self.lblTitulo.setStyleSheet(u"background-color: rgb(183, 141, 180);\n"
"color: white;\n"
"font-size: 15pt;\n"
"font-weight: bold;")
        self.lblTitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.grupoControles = QGroupBox(Dialog)
        self.grupoControles.setObjectName(u"grupoControles")
        self.grupoControles.setGeometry(QRect(50, 110, 510, 165))
        self.lblCancion = QLabel(self.grupoControles)
        self.lblCancion.setObjectName(u"lblCancion")
        self.lblCancion.setGeometry(QRect(20, 25, 470, 25))
        self.lblCancion.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.btnAnterior = QPushButton(self.grupoControles)
        self.btnAnterior.setObjectName(u"btnAnterior")
        self.btnAnterior.setGeometry(QRect(15, 60, 85, 35))
        font = QFont()
        font.setPointSize(20)
        self.btnAnterior.setFont(font)
        self.btnReproducir = QPushButton(self.grupoControles)
        self.btnReproducir.setObjectName(u"btnReproducir")
        self.btnReproducir.setGeometry(QRect(110, 60, 95, 35))
        self.btnReproducir.setFont(font)
        self.btnPausar = QPushButton(self.grupoControles)
        self.btnPausar.setObjectName(u"btnPausar")
        self.btnPausar.setGeometry(QRect(215, 60, 85, 35))
        self.btnDetener = QPushButton(self.grupoControles)
        self.btnDetener.setObjectName(u"btnDetener")
        self.btnDetener.setGeometry(QRect(310, 60, 85, 35))
        font1 = QFont()
        font1.setPointSize(35)
        self.btnDetener.setFont(font1)
        self.btnSiguiente = QPushButton(self.grupoControles)
        self.btnSiguiente.setObjectName(u"btnSiguiente")
        self.btnSiguiente.setGeometry(QRect(405, 60, 90, 35))
        self.btnSiguiente.setFont(font)
        self.labelVol = QLabel(self.grupoControles)
        self.labelVol.setObjectName(u"labelVol")
        self.labelVol.setGeometry(QRect(20, 115, 65, 20))
        self.sliderVolumen = QSlider(self.grupoControles)
        self.sliderVolumen.setObjectName(u"sliderVolumen")
        self.sliderVolumen.setGeometry(QRect(95, 115, 340, 20))
        self.sliderVolumen.setOrientation(Qt.Orientation.Horizontal)
        self.valorVolumen = QLabel(self.grupoControles)
        self.valorVolumen.setObjectName(u"valorVolumen")
        self.valorVolumen.setGeometry(QRect(445, 115, 50, 20))
        self.grupoBiblioteca = QGroupBox(Dialog)
        self.grupoBiblioteca.setObjectName(u"grupoBiblioteca")
        self.grupoBiblioteca.setGeometry(QRect(50, 290, 510, 160))
        self.listBiblioteca = QListWidget(self.grupoBiblioteca)
        self.listBiblioteca.setObjectName(u"listBiblioteca")
        self.listBiblioteca.setGeometry(QRect(15, 25, 330, 120))
        self.btnAgregarCancion = QPushButton(self.grupoBiblioteca)
        self.btnAgregarCancion.setObjectName(u"btnAgregarCancion")
        self.btnAgregarCancion.setGeometry(QRect(360, 35, 135, 40))
        self.btnEliminarCancion = QPushButton(self.grupoBiblioteca)
        self.btnEliminarCancion.setObjectName(u"btnEliminarCancion")
        self.btnEliminarCancion.setGeometry(QRect(360, 90, 135, 40))
        self.grupoPlaylists = QGroupBox(Dialog)
        self.grupoPlaylists.setObjectName(u"grupoPlaylists")
        self.grupoPlaylists.setGeometry(QRect(580, 110, 320, 340))
        self.listPlaylists = QListWidget(self.grupoPlaylists)
        self.listPlaylists.setObjectName(u"listPlaylists")
        self.listPlaylists.setGeometry(QRect(15, 25, 290, 170))
        self.btnCrearPlaylist = QPushButton(self.grupoPlaylists)
        self.btnCrearPlaylist.setObjectName(u"btnCrearPlaylist")
        self.btnCrearPlaylist.setGeometry(QRect(15, 205, 290, 35))
        self.btnAgregarAPlaylist = QPushButton(self.grupoPlaylists)
        self.btnAgregarAPlaylist.setObjectName(u"btnAgregarAPlaylist")
        self.btnAgregarAPlaylist.setGeometry(QRect(15, 250, 290, 35))
        self.btnEliminarPlaylist = QPushButton(self.grupoPlaylists)
        self.btnEliminarPlaylist.setObjectName(u"btnEliminarPlaylist")
        self.btnEliminarPlaylist.setGeometry(QRect(15, 295, 290, 35))

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Reproductor - Pr\u00e1ctica 2", None))
        self.lblTitulo.setText(QCoreApplication.translate("Dialog", u"Multimedia - Pr\u00e1ctica 2", None))
        self.grupoControles.setTitle(QCoreApplication.translate("Dialog", u"Controles", None))
        self.lblCancion.setText(QCoreApplication.translate("Dialog", u"Sin canci\u00f3n", None))
        self.btnAnterior.setText(QCoreApplication.translate("Dialog", u"\u25c2\u25c2", None))
        self.btnReproducir.setText(QCoreApplication.translate("Dialog", u"\u25b6", None))
        self.btnPausar.setText(QCoreApplication.translate("Dialog", u"\u258c\u258c", None))
        self.btnDetener.setText(QCoreApplication.translate("Dialog", u"\u25aa", None))
        self.btnSiguiente.setText(QCoreApplication.translate("Dialog", u"\u25b8\u25b8", None))
        self.labelVol.setText(QCoreApplication.translate("Dialog", u"Volumen:", None))
        self.valorVolumen.setText(QCoreApplication.translate("Dialog", u"70%", None))
        self.grupoBiblioteca.setTitle(QCoreApplication.translate("Dialog", u"Biblioteca", None))
        self.btnAgregarCancion.setText(QCoreApplication.translate("Dialog", u"Agregar canci\u00f3n", None))
        self.btnEliminarCancion.setText(QCoreApplication.translate("Dialog", u"Eliminar canci\u00f3n", None))
        self.grupoPlaylists.setTitle(QCoreApplication.translate("Dialog", u"Playlists", None))
        self.btnCrearPlaylist.setText(QCoreApplication.translate("Dialog", u"Crear playlist", None))
        self.btnAgregarAPlaylist.setText(QCoreApplication.translate("Dialog", u"Agregar a playlist", None))
        self.btnEliminarPlaylist.setText(QCoreApplication.translate("Dialog", u"Eliminar playlist", None))
    # retranslateUi

