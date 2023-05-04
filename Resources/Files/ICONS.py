import os
from enum import Enum

import PyQt5
from PyQt5 import QtGui
from PyQt5.QtCore import Qt, QRect
from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import QLabel, QPushButton
ON_COLOR = QColor(253, 191, 30)
OFF_COLOR = QColor(255, 255, 255)
RECORD_COLOR = QColor(255, 0, 0)


class ICONS(Enum):
    LOGO = ("Resources/AP.png", 'white')
    # Movement
    CLOCKWISE = ("Resources/Icons/Movement/Clockwise.png", 'white')
    ANTICLOCKWISE = ("Resources/Icons/Movement/Anticlockwise.png", 'white')
    FORWARD = ("Resources/Icons/Movement/Forward.png", 'white')
    BACKWARD = ("Resources/Icons/Movement/Backward.png", 'white')
    UP = ("Resources/Icons/Movement/Up.png", 'white')
    DOWN = ("Resources/Icons/Movement/Down.png", 'white')
    LEFT = ("Resources/Icons/Movement/Left.png", 'white')
    RIGHT = ("Resources/Icons/Movement/Right.png", 'white')
    # Indicators
    CONTROLLER = ("Resources/Icons/Indicators/Joystick.png", 'white')
    CAMERA = ("Resources/Icons/Indicators/NoCamera.png", 'white')
    USB = ("Resources/Icons/Indicators/USB.png", 'white')
    RECORD = ("Resources/Icons/Indicators/Record.png",'white')
    SCREENSHOT = ("Resources/Icons/Indicators/Screenshot.png", 'white')
    FULLSCREEN = ("Resources/Icons/Indicators/FullScreen.png", 'white')
    PUMP = ("Resources/Icons/Indicators/pump.png", 'white')
    MOTION_ESP = ("Resources/Icons/Indicators/thruster.png", 'white')
    AUX_ESP = ("Resources/Icons/Indicators/gripper.png", 'white')
    RASPBERRY=("Resources/Icons/Indicators/raspberryPI.png", 'white')

    print("All ICONS LOADED")
    def __init__(self, path, color):
        self.path = path
        self.color = color
        self.icon, self.mask = None, None


    @staticmethod
    def load():
        for icon_object in ICONS:
            icon_object.icon = QtGui.QPixmap(icon_object.path)
            assert not icon_object.icon.isNull(), "ERROR in loading " + icon_object.__str__()
            icon_object.mask = icon_object.icon.createMaskFromColor(QColor(icon_object.color), Qt.MaskOutColor)

    def on(self, label: QLabel):
        if isinstance(label,QLabel):
              label.setPixmap(self.resizePixMap(self.fill(ON_COLOR), label.geometry()))
        elif isinstance(label,QPushButton):
            icon1 = QtGui.QIcon()
            icon1.addPixmap(self.resizePixMap(self.fill(ON_COLOR), label.geometry()))
            label.setIcon(icon1)

    def off(self, label: QLabel):
        if isinstance(label,QLabel):
              label.setPixmap(self.resizePixMap(self.fill(OFF_COLOR), label.geometry()))
        elif isinstance(label,QPushButton):
            icon1 = QtGui.QIcon()
            icon1.addPixmap(self.resizePixMap(self.fill(OFF_COLOR), label.geometry()))
            label.setIcon(icon1)



    def default(self, label: QLabel, scale=True):
        if label:
            if scale:
                label.setPixmap(self.resizePixMap(self.icon, PyQt5.QtCore.QRect(377, 13, 96, 96)))
                print("label geometry:", label.geometry())
                # label.geometry2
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


