import cv2
from PyQt5 import QtWidgets, QtCore
from PyQt5.QtCore import pyqtSlot, pyqtSignal
from PyQt5.QtGui import QPixmap, QImage
from PyQt5.QtWidgets import QLabel
from numpy import ndarray


from Resources.Utils import configurations_loader
from Views.ControlGui import Ui_MainWindow

class ControlGui(QtWidgets.QMainWindow):
    mission_one_signal = pyqtSignal(dict)

    def __init__(self, parent=None):
        QtWidgets.QMainWindow.__init__(self, parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.cfg = configurations_loader()
        # Setting Up Icons.
        self.no_camera_icon = QPixmap("Resources/Icons/NoCamera.png")
        self.ui.logoLabel.setPixmap(QPixmap("Resources/Icons/AP.png"))

        # { Label - Camera } Linking

        cams = self.cfg.get("Cameras")
        self.camLabels = [self.ui.mainCamLabel, self.ui.cam2Label, self.ui.cam3Label, self.ui.cam4Label, self.ui.cam5Label]
        self.camMap = {}
        self.ui.mainCamLabel.mouseDoubleClickEvent = lambda _: self.switch_cams(self.ui.mainCamLabel)
        self.ui.cam2Label.mouseDoubleClickEvent = lambda _: self.switch_cams(self.ui.cam2Label)
        self.ui.cam3Label.mouseDoubleClickEvent = lambda _: self.switch_cams(self.ui.cam3Label)
        self.ui.cam4Label.mouseDoubleClickEvent = lambda _: self.switch_cams(self.ui.cam4Label)
        self.ui.cam5Label.mouseDoubleClickEvent = lambda _: self.switch_cams(self.ui.cam5Label)

        for cam, lbl in zip(cams, self.camLabels):
            cam = str(cam)
            self.camMap[cam] = lbl
            lbl.setObjectName(cam)
            self.disconnect_cam(cam)

        print("Loaded")

    def switch_cams(self, lbl):
        main_lbl = self.ui.mainCamLabel
        if lbl is not main_lbl:
            lbl_idx = lbl.objectName()
            main_idx = main_lbl.objectName()
            lbl.setObjectName(main_idx)
            main_lbl.setObjectName(lbl_idx)
            self.camMap[lbl_idx] = main_lbl
            self.camMap[main_idx] = lbl
            self.disconnect_cam(lbl_idx)
            self.disconnect_cam(main_idx)

    @pyqtSlot(ndarray, str)
    def receive_frame(self, frame, cam_name):
        frame_og = frame.copy()

        h, w, c = frame.shape
        bytes_per_line = c * w
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        q_img = QImage(frame.data, w, h, bytes_per_line, QImage.Format_RGB888)
        label: 'QLabel' = self.camMap[cam_name]
        p = q_img.scaled(label.size(), QtCore.Qt.KeepAspectRatio)
        label.setPixmap(QPixmap(p))

    @pyqtSlot(str)
    def disconnect_cam(self, cam_name: str):
        label = self.camMap[cam_name]
        label.setPixmap(self.no_camera_icon)


