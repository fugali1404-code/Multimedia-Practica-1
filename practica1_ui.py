# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'practica1.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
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
    QPushButton, QSizePolicy, QSlider, QTextBrowser,
    QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(1000, 500)
        font = QFont()
        font.setItalic(True)
        Dialog.setFont(font)
        self.textBrowser = QTextBrowser(Dialog)
        self.textBrowser.setObjectName(u"textBrowser")
        self.textBrowser.setGeometry(QRect(60, 20, 871, 91))
        font1 = QFont()
        font1.setFamilies([u"Rage"])
        font1.setPointSize(20)
        font1.setBold(True)
        font1.setItalic(False)
        self.textBrowser.setFont(font1)
        self.textBrowser.setStyleSheet(u"background-color: rgb(85, 0, 0);\n"
"color: white;")
        self.imagenPedro = QLabel(Dialog)
        self.imagenPedro.setObjectName(u"imagenPedro")
        self.imagenPedro.setGeometry(QRect(640, 130, 281, 261))
        self.imagenPedro.setStyleSheet(u"background-image: url(\"C:/Users/User/Downloads/pedropedro.png\");\n"
"background-position: center;\n"
"background-repeat: no-repeat;\n"
"border-radius: 110px;\n"
"border: none;")
        self.imagenPedro.setScaledContents(True)
        self.grupoTransformaciones = QGroupBox(Dialog)
        self.grupoTransformaciones.setObjectName(u"grupoTransformaciones")
        self.grupoTransformaciones.setGeometry(QRect(70, 130, 521, 151))
        self.botonDer = QPushButton(self.grupoTransformaciones)
        self.botonDer.setObjectName(u"botonDer")
        self.botonDer.setGeometry(QRect(10, 90, 241, 41))
        self.botonIzq = QPushButton(self.grupoTransformaciones)
        self.botonIzq.setObjectName(u"botonIzq")
        self.botonIzq.setGeometry(QRect(10, 30, 241, 41))
        font2 = QFont()
        font2.setFamilies([u"Rage"])
        font2.setPointSize(18)
        font2.setItalic(True)
        self.botonIzq.setFont(font2)
        self.botonHor = QPushButton(self.grupoTransformaciones)
        self.botonHor.setObjectName(u"botonHor")
        self.botonHor.setGeometry(QRect(270, 90, 241, 41))
        self.botonVert = QPushButton(self.grupoTransformaciones)
        self.botonVert.setObjectName(u"botonVert")
        self.botonVert.setGeometry(QRect(270, 30, 241, 41))
        self.groupBox = QGroupBox(Dialog)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(70, 300, 521, 141))
        self.Desenfoque = QLabel(self.groupBox)
        self.Desenfoque.setObjectName(u"Desenfoque")
        self.Desenfoque.setGeometry(QRect(10, 30, 71, 16))
        self.valorDesenfoque = QLabel(self.groupBox)
        self.valorDesenfoque.setObjectName(u"valorDesenfoque")
        self.valorDesenfoque.setGeometry(QRect(250, 50, 31, 16))
        self.sliderDesenfoque = QSlider(self.groupBox)
        self.sliderDesenfoque.setObjectName(u"sliderDesenfoque")
        self.sliderDesenfoque.setGeometry(QRect(10, 50, 231, 16))
        self.sliderDesenfoque.setOrientation(Qt.Orientation.Horizontal)
        self.botonNegativo = QPushButton(self.groupBox)
        self.botonNegativo.setObjectName(u"botonNegativo")
        self.botonNegativo.setGeometry(QRect(300, 20, 211, 31))
        self.pushButton = QPushButton(self.groupBox)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(300, 60, 211, 31))
        self.pushButton_2 = QPushButton(self.groupBox)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setGeometry(QRect(300, 100, 211, 26))
        self.valorNitidez = QLabel(self.groupBox)
        self.valorNitidez.setObjectName(u"valorNitidez")
        self.valorNitidez.setGeometry(QRect(250, 100, 31, 16))
        self.sliderNitidez = QSlider(self.groupBox)
        self.sliderNitidez.setObjectName(u"sliderNitidez")
        self.sliderNitidez.setGeometry(QRect(10, 100, 231, 16))
        self.sliderNitidez.setOrientation(Qt.Orientation.Horizontal)
        self.Nitidez = QLabel(self.groupBox)
        self.Nitidez.setObjectName(u"Nitidez")
        self.Nitidez.setGeometry(QRect(10, 80, 49, 16))
        self.botonRestablecer = QPushButton(Dialog)
        self.botonRestablecer.setObjectName(u"botonRestablecer")
        self.botonRestablecer.setGeometry(QRect(630, 410, 131, 26))
        self.botonRestablecer.setCheckable(True)

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.textBrowser.setHtml(QCoreApplication.translate("Dialog", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Rage'; font-size:20pt; font-weight:700; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:22pt; font-weight:400; font-style:italic;\">Multimedia <br />Practica 1</span></p></body></html>", None))
        self.imagenPedro.setText("")
        self.grupoTransformaciones.setTitle(QCoreApplication.translate("Dialog", u"Transformaciones", None))
        self.botonDer.setText(QCoreApplication.translate("Dialog", u"girar 90\u00b0 derecha", None))
        self.botonIzq.setText(QCoreApplication.translate("Dialog", u"girar 90\u00b0 izquierda", None))
        self.botonHor.setText(QCoreApplication.translate("Dialog", u"Espejo horizontal ", None))
        self.botonVert.setText(QCoreApplication.translate("Dialog", u"Espejo vertical", None))
        self.groupBox.setTitle(QCoreApplication.translate("Dialog", u"Efectos", None))
        self.Desenfoque.setText(QCoreApplication.translate("Dialog", u"Desenfoque", None))
        self.valorDesenfoque.setText(QCoreApplication.translate("Dialog", u"num", None))
        self.botonNegativo.setText(QCoreApplication.translate("Dialog", u"Negativo", None))
        self.pushButton.setText(QCoreApplication.translate("Dialog", u"PushButton", None))
        self.pushButton_2.setText(QCoreApplication.translate("Dialog", u"PushButton", None))
        self.valorNitidez.setText(QCoreApplication.translate("Dialog", u"num", None))
        self.Nitidez.setText(QCoreApplication.translate("Dialog", u"Nitidez", None))
        self.botonRestablecer.setText(QCoreApplication.translate("Dialog", u"Restablecer", None))
    # retranslateUi

