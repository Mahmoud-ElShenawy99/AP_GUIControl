from enum import Enum

import PyQt5
from PyQt5 import QtGui
from PyQt5.QtCore import Qt, QRect
from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import QLabel, QPushButton
from PyQt5 import QtCore
ON_COLOR = QColor(253, 191, 30)
OFF_COLOR = QColor(255, 255, 255)
RECORD_COLOR = QColor(255, 0, 0)


class ICONS(Enum):
    LOGO = ("resources/AP.png", 'white')
    # Movement
    CLOCKWISE = ("resources/Icons/Movement/Clockwise.png", 'white')
    ANTICLOCKWISE = ("resources/Icons/Movement/Anticlockwise.png", 'white')
    FORWARD = ("resources/Icons/Movement/Forward.png", 'white')
    BACKWARD = ("resources/Icons/Movement/Backward.png", 'white')
    UP = ("resources/Icons/Movement/Up.png", 'white')
    DOWN = ("resources/Icons/Movement/Down.png", 'white')
    LEFT = ("resources/Icons/Movement/Left.png", 'white')
    RIGHT = ("resources/Icons/Movement/Right.png", 'white')
    # Indicators
    CONTROLLER = ("resources/Icons/Indicators/Joystick.png", 'white')
    CAMERA = ("resources/Icons/Indicators/NoCamera.png", 'white')
    USB = ("resources/Icons/Indicators/USB.png", 'white')
    RECORD = ("resources/rec(1).png", 'white')
    def __init__(self, path, color):
        self.path = path
        self.color = color
        self.icon, self.mask = None, None
        self.icon2 = QtGui.QIcon()

    @staticmethod
    def load():
        for icon in ICONS:
            icon.icon = QtGui.QPixmap(icon.path)
            print("Loaded")
            assert not icon.icon.isNull(), "ERROR in loading " + icon.__str__()
            icon.mask = icon.icon.createMaskFromColor(QColor(icon.color), Qt.MaskOutColor)

    def on(self, label: QLabel):
        label.setPixmap(self.resizePixMap(self.fill(ON_COLOR), label.geometry()))

    def off(self, label: QLabel):
        label.setPixmap(self.resizePixMap(self.fill(OFF_COLOR), label.geometry()))



    def default(self, label: QLabel, scale=True):
        if label:
            if scale:
                label.setPixmap(self.resizePixMap(self.icon, PyQt5.QtCore.QRect(377, 13, 96, 96)))
                print("label geometry:", label.geometry())
                # label.geometry()
            else:
                label.setPixmap(self.icon)

    def fill(self, color):
        if self.color is not color:
            self.icon.fill((QColor(color)))
            self.icon.setMask(self.mask)
        return self.icon

    @property
    def QIcon(self):
        return QtGui.QIcon(self.icon)

    @staticmethod
    def resizePixMap(pix_map, geometry: QRect):
        return pix_map.scaledToWidth(geometry.width() - 5)


