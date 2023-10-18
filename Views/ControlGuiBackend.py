import os

from PyQt5 import QtWidgets
from PyQt5.QtCore import pyqtSlot, pyqtSignal, QTimer, QTime
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QLabel
from numpy import ndarray

from Views.ConfigurationsBackend import Configurations
from Resources.Files.ICONS import ICONS
import cv2
from Utils import set_label_img
from Views.ControlGui import Ui_MainWindow
from Resources.Files.JsonConfigFile import jsonConfigObject
import requests


import platform    # For getting the operating system name
import subprocess  # For executing a shell command



class ControlGui(QtWidgets.QMainWindow):
    mission_one_signal = pyqtSignal(dict)
    pid_signal=pyqtSignal(int)

    def __init__(self, parent=None):
        QtWidgets.QMainWindow.__init__(self, parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.configurationsBackEnd = Configurations(self)
        self.record_flag=False
        # Setting Up Icons.
        self.no_camera_icon = QPixmap("Resources/Icons/Indicators/NoCamera.png")
        self.ui.logoLabel.setPixmap(QPixmap("Resources/pAP.png"))
        cams = jsonConfigObject.get_cameras()
        self.camLabels = [self.ui.leftCameraLabel, self.ui.rightCameraLabel]
        self.camMap = {}

        self.time_timer = QTimer()
        self.time = QTime(0, 0, 0)
        self.time_timer.timeout.connect(self.progress)
        self.counter=0
        self.startTimerFlag = False
        self.esp_ip = jsonConfigObject.get_float()["Address"]
        self.PID=False
        self.ui.PIDButton.clicked.connect(self.toggle_PID)
        self.float_on=False
        # self.ui.mainCamLabel.mouseDoubleClickEvent = lambda _: self.switch_cams(self.ui.mainCamLabel)
        # self.ui.cam2Label.mouseDoubleClickEvent = lambda _: self.switch_cams(self.ui.cam2Label)
        # self.ui.cam3Label.mouseDoubleClickEvent = lambda _: self.switch_cams(self.ui.cam3Label)
        # self.ui.cam4Label.mouseDoubleClickEvent = lambda _: self.switch_cams(self.ui.cam4Label)
        # self.ui.cam5Label.mouseDoubleClickEvent = lambda _: self.switch_cams(self.ui.cam5Label)
        for cam, lbl in zip(cams, self.camLabels):
            cam = str(cam)
            self.camMap[cam] = lbl
            lbl.setObjectName(cam)
            self.disconnect_cam(cam)

        self.style_button = "color: rgb(255, 255, 255);border: 2px solid white;border-radius: 25px;"
        self.style_off = self.style_button + "background-color: rgb(2, 89, 168);"
        self.style_on = self.style_button + "background-color:rgb(254,200,23);"

    # def switch_cams(self, lbl):
    #     main_lbl = self.ui.mainCamLabel
    #     if lbl is not main_lbl:
    #         lbl_idx = lbl.objectName()
    #         main_idx = main_lbl.objectName()
    #         lbl.setObjectName(main_idx)
    #         main_lbl.setObjectName(lbl_idx)
    #         self.camMap[lbl_idx] = main_lbl
    #         self.camMap[main_idx] = lbl
    #         self.disconnect_cam(lbl_idx)
    #         self.disconnect_cam(main_idx)

    @pyqtSlot(ndarray, str)
    def receive_frame(self, frame, cam_name):
        # frame = cv2.rotate(frame,cv2.ROTATE_180)
        label: 'QLabel' = self.camMap[cam_name]
        set_label_img(frame, label)

    @pyqtSlot(str)
    def disconnect_cam(self, cam_name: str):
        label = self.camMap[cam_name]
        label.setPixmap(self.no_camera_icon)


    def show_rov_stats(self, msg: dict[str, str]):
        if msg["is_pump_on"]:
            ICONS.PUMP.on(self.ui.pumpLabel)
        else:
            ICONS.PUMP.off(self.ui.pumpLabel)
        self.show_direction(msg)
        self.show_speed(int(msg["speed"]))
        self.show_speed_progress(int(msg["speed"]))

    def show_direction(self,msg):
        if (msg["horizontal_motion"] == "forward"):
            ICONS.FORWARD.on(self.ui.forwardLabel)
            ICONS.BACKWARD.off(self.ui.backwardLabel)
            ICONS.RIGHT.off(self.ui.rightLabel)
            ICONS.LEFT.off(self.ui.leftLabel)
        elif (msg["horizontal_motion"] == "backward"):
            ICONS.BACKWARD.on(self.ui.backwardLabel)
            ICONS.FORWARD.off(self.ui.forwardLabel)
            ICONS.RIGHT.off(self.ui.rightLabel)
            ICONS.LEFT.off(self.ui.leftLabel)
        elif (msg["horizontal_motion"] == "right"):
            ICONS.RIGHT.on(self.ui.rightLabel)
            ICONS.FORWARD.off(self.ui.forwardLabel)
            ICONS.BACKWARD.off(self.ui.backwardLabel)
            ICONS.LEFT.off(self.ui.leftLabel)
        elif (msg["horizontal_motion"] == "left"):
            ICONS.LEFT.on(self.ui.leftLabel)
            ICONS.FORWARD.off(self.ui.forwardLabel)
            ICONS.BACKWARD.off(self.ui.backwardLabel)
            ICONS.RIGHT.off(self.ui.rightLabel)
        elif (msg["horizontal_motion"] == "rotate_right"):
            ICONS.CLOCKWISE.on(self.ui.clockwiseLabel)
            ICONS.ANTICLOCKWISE.off(self.ui.anticlockwiseLabel)
            ICONS.LEFT.off(self.ui.leftLabel)
            ICONS.FORWARD.off(self.ui.forwardLabel)
            ICONS.BACKWARD.off(self.ui.backwardLabel)
            ICONS.RIGHT.off(self.ui.rightLabel)
        elif (msg["horizontal_motion"] == "rotate_left"):
            ICONS.ANTICLOCKWISE.on(self.ui.anticlockwiseLabel)
            ICONS.CLOCKWISE.off(self.ui.clockwiseLabel)
            ICONS.LEFT.off(self.ui.leftLabel)
            ICONS.FORWARD.off(self.ui.forwardLabel)
            ICONS.BACKWARD.off(self.ui.backwardLabel)
            ICONS.RIGHT.off(self.ui.rightLabel)
        else:
            ICONS.FORWARD.off(self.ui.forwardLabel)
            ICONS.BACKWARD.off(self.ui.backwardLabel)
            ICONS.RIGHT.off(self.ui.rightLabel)
            ICONS.LEFT.off(self.ui.leftLabel)
            ICONS.ANTICLOCKWISE.off(self.ui.anticlockwiseLabel)
            ICONS.CLOCKWISE.off(self.ui.clockwiseLabel)
        if (msg["vertical_motion"] == "up"):
            ICONS.UP.on(self.ui.upLabel)
            ICONS.DOWN.off(self.ui.downLabel)
        elif (msg["vertical_motion"] == "down"):
            ICONS.DOWN.on(self.ui.downLabel)
            ICONS.UP.off(self.ui.upLabel)
        else:
            ICONS.UP.off(self.ui.upLabel)
            ICONS.DOWN.off(self.ui.downLabel)

    def show_speed(self, speed):
        if 0 < speed <= 25:
            self.ui.speedNameLabel.setStyleSheet("border:none;\n"
                                                 "border-color:none;\n"
                                                 "color: rgb(5, 255, 242);")
        elif 26 < speed <= 50:
            self.ui.speedNameLabel.setStyleSheet("border:none;\n"
                                                 "border-color:none;\n"
                                                 "color: rgb(210, 191, 30);")
        elif 51 < speed <= 70:
            self.ui.speedNameLabel.setStyleSheet("border:none;\n"
                                                 "border-color:none;\n"
                                                 "color: rgb(194, 129, 0);")
        elif 71 < speed <= 90:
            self.ui.speedNameLabel.setStyleSheet("border:none;\n"
                                                 "border-color:none;\n"
                                                 "color: rgb(255, 0, 0);")

    def show_speed_progress(self, value):
        styleSheet = """
                       QFrame{
                       	border-radius: 65px;
                       	background-color: qconicalgradient(cx:0.5, cy:0.5, angle:90, stop:{STOP_1} rgba(255, 255, 255, 0), stop:{STOP_2} rgba({r}, {g}, {b}, 255));
                       }
                       """
        progress = (100 - value) / 100.0
        self.ui.speedValueLabel.display(str(value))
        stop_1 = str(progress - 0.001)
        stop_2 = str(progress)
        newStylesheet = styleSheet.replace("{STOP_1}", stop_1).replace("{STOP_2}", stop_2).replace("{r}",
                                                                                                   str(5)).replace(
            "{g}", str(255)).replace("{b}", str(242))

        if 0.36 < progress <= 0.67:
            newStylesheet = styleSheet.replace("{STOP_1}", stop_1).replace("{STOP_2}", stop_2).replace("{r}",
                                                                                                       str(253)).replace(
                "{g}", str(191)).replace("{b}", str(30))

        elif 0.22 <= progress <= 0.37:
            newStylesheet = styleSheet.replace("{STOP_1}", stop_1).replace("{STOP_2}", stop_2).replace("{r}",
                                                                                                       str(194)).replace(
                "{g}", str(129)).replace("{b}", str(0))

        elif progress <= 0.22:
            newStylesheet = styleSheet.replace("{STOP_1}", stop_1).replace("{STOP_2}", stop_2).replace("{r}",
                                                                                                       str(255)).replace(
                "{g}", str(0)).replace("{b}", str(0))
        self.ui.speedCircularProgress.setStyleSheet(newStylesheet)

    def toggle_record(self):
        if not self.record_flag:
            ICONS.RECORD.on(self.ui.recordButton)
            print("Recording Started")
            self.record_flag=True
        else:
            self.record_flag=False
            print("Recording Stopped")
            ICONS.RECORD.off(self.ui.recordButton)


    def startCircularTimer(self):
        # TIMER IN MILLISECONDS
        if not self.startTimerFlag:
            self.time_timer.start(1000)
            self.startTimerFlag = True

    def restartCircularTimer(self):
        self.counter = 0
        self.progressBarValue(0)
        self.time = QTime(0, 0, 0)
        self.ui.timerNumberLabel.setText(self.time.toString("mm:ss"))

    def progress(self):
        # global jumper
        value = self.counter
        # global time
        self.time = self.time.addSecs(1)
        self.ui.timerNumberLabel.setText(self.time.toString("mm:ss" if self.time.hour() == 0 else "hh:mm:ss"))
        if value >= 100: value = 1.000
        self.progressBarValue(value)
        if self.counter > 100:
            self.timer.stop()
        self.counter += 0.11

    def stopCircularTimer(self):
        self.time_timer.stop()
        self.startTimerFlag = False

    def progressBarValue(self, value):
        # PROGRESSBAR STYLESHEET BASE
        styleSheet = """
               QFrame{
               	border-radius: 90px;
               	background-color: qconicalgradient(cx:0.5, cy:0.5, angle:90, stop:{STOP_1} rgba(255, 255, 255, 0), stop:{STOP_2} rgba({r}, {g}, {b}, 255));
               }
               """
        progress = (100 - value) / 100.0
        stop_1 = str(progress - 0.001)
        stop_2 = str(progress)
        newStylesheet = styleSheet.replace("{STOP_1}", stop_1).replace("{STOP_2}", stop_2).replace("{r}",
                                                                                                   str(5)).replace(
            "{g}", str(255)).replace("{b}", str(242))
        if 0.32 < progress <= 0.67:
            newStylesheet = styleSheet.replace("{STOP_1}", stop_1).replace("{STOP_2}", stop_2).replace("{r}",
                                                                                                       str(253)).replace(
                "{g}", str(191)).replace("{b}", str(30))
        elif progress <= 0.33:
            newStylesheet = styleSheet.replace("{STOP_1}", stop_1).replace("{STOP_2}", stop_2).replace("{r}",
                                                                                                       str(255)).replace(
                "{g}", str(0)).replace("{b}", str(0))
        self.ui.circularBg.setStyleSheet(newStylesheet)

    def show_pi_stat(self,connected):
        if connected:
            ICONS.RASPBERRY.on(self.ui.raspberryPiLabel)
        else:
            ICONS.RASPBERRY.off(self.ui.raspberryPiLabel)

    def show_motion_esp(self,connected):
        if connected:
            ICONS.MOTION_ESP.on(self.ui.motionEspLabel)
        else:
            ICONS.MOTION_ESP.off(self.ui.motionEspLabel)

    def show_aux_esp(self,connected):
        if connected:
            ICONS.AUX_ESP.on(self.ui.auxEspLabel)
        else:
            ICONS.AUX_ESP.off(self.ui.auxEspLabel)

    def toggle_PID(self):
        if self.PID:
            self.PID=False
            self.pid_signal.emit(1)
            # ros_node.toggle_pid()
            self.ui.PIDButton.setStyleSheet(self.style_off)
        else:
            self.PID=True
            self.pid_signal.emit(1)
            # ros_node.toggle_pid()
            self.ui.PIDButton.setStyleSheet(self.style_on)

    def receive_float(self,message):
        self.ui.floatLineEdit.setText("   "+ str(message))
    
    def toggle_float(self):
        print("inside")
        try:
            esp_url = "http://"+self.esp_ip+"/signal"
            response = requests.post(esp_url, data={'signal':0 })
            self.ui.floatButton.setStyleSheet(self.style_on)
            self.ui.floatLabel.setText("Strt"+response.text)
        except:
            self.ui.floatLabel.setText("Failed")
