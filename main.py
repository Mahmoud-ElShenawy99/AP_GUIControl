import os
import sys
from datetime import datetime
from Models.A.ros_interface import RosThread
from PyQt5 import QtWidgets, QtCore
from PyQt5.QtCore import QThread
from Models.Camera.CameraWorker import CameraWorker
from Resources.Files.ICONS import ICONS
from Views.ControlGuiBackend import ControlGui
from Resources.Files.JsonConfigFile import jsonConfigObject
from Models.float import Float
from Models.system_test import SystemTest
from Models.A.pid_ros_interface import PIDRosThread
import rclpy

if __name__ == '__main__':
    rclpy.init()
    app = QtWidgets.QApplication(sys.argv)
    ICONS.load()
    ui = ControlGui()
    cams = jsonConfigObject.get_cameras()
    cam_workers = list()

    #ros
    ros_thread=QThread()
    ros_node = RosThread()
    ros_node.moveToThread(ros_thread)
    ros_thread.started.connect(ros_node.run)
    ros_thread.start()
    

    #ros
    ros_send_thread=QThread()
    ros_send_node = PIDRosThread()
    ros_send_node.moveToThread(ros_send_thread)
    ros_send_thread.started.connect(ros_send_node.run)
    ros_send_thread.start()
    
    #Float
    float_thread=QThread()
    float=Float()
    float.float_messages.connect(ui.receive_float)
    float.moveToThread(float_thread)
    float_thread.started.connect(float.do_work)
    float_thread.start()

    ui.pid_signal.connect(ros_send_node.toggle_pid)
    ui.ui.floatButton.clicked.connect(ui.toggle_float)
    #test system
    ping_pi_thread=QThread()
    underwater_system_test=SystemTest()
    underwater_system_test.moveToThread(ping_pi_thread)
    underwater_system_test.pi_is_connected_signal.connect(ui.show_pi_stat)
    underwater_system_test.motion_esp_is_connected_signal.connect(ui.show_motion_esp)
    underwater_system_test.aux_esp_is_connected_signal.connect(ui.show_aux_esp)
    ping_pi_thread.started.connect(underwater_system_test.test_system)
    ping_pi_thread.start()


    os.mkdir("Resources/Data/%s" % datetime.now().strftime("%d-%m-%y %H'%M'%S"))
    if cams['right'].get("Enabled"):
        cam1_thread = QThread()
        cam1_worker = CameraWorker('right')
        cam1_worker.moveToThread(cam1_thread)
        cam1_thread.started.connect(cam1_worker.work)
        cam1_worker.changeCamPixmap.connect(ui.receive_frame)
        ui.ui.recordButton.clicked.connect(cam1_worker.toggle_record)
        cam1_worker.record_signal.connect(ui.toggle_record)
        ui.ui.screenshotButton.clicked.connect(cam1_worker.screenshot)
        cam1_thread.start()

    if cams['left'].get("Enabled"):
        cam2_thread = QThread()
        cam2_worker = CameraWorker('left')
        cam2_worker.moveToThread(cam2_thread)
        cam2_thread.started.connect(cam2_worker.work)
        cam2_worker.changeCamPixmap.connect(ui.receive_frame)
        ui.ui.recordButton.clicked.connect(cam2_worker.toggle_record)
        # cam2_worker.record_signal.connect(ui.toggle_record)
        ui.ui.screenshotButton.clicked.connect(cam2_worker.screenshot)
        cam2_thread.start()

    if cams['cam3'].get("Enabled"):
        cam3_thread = QThread()
        cam3_worker = CameraWorker('cam3')
        cam3_worker.moveToThread(cam3_thread)
        cam3_thread.started.connect(cam3_worker.work)
        cam3_worker.changeCamPixmap.connect(ui.receive_frame)
        ui.ui.recordButton.clicked.connect(cam3_worker.toggle_record)
        cam3_worker.record_signal.connect(ui.toggle_record)
        ui.ui.screenshotButton.clicked.connect(cam3_worker.screenshot)
        cam3_thread.start()

    if cams['cam4'].get("Enabled"):
        cam4_thread = QThread()
        cam4_worker = CameraWorker('cam4')
        cam4_worker.moveToThread(cam4_thread)
        cam4_thread.started.connect(cam4_worker.work)
        cam4_worker.changeCamPixmap.connect(ui.receive_frame)
        ui.ui.recordButton.clicked.connect(cam4_worker.toggle_record)
        cam4_worker.record_signal.connect(ui.toggle_record)
        ui.ui.screenshotButton.clicked.connect(cam4_worker.screenshot)
        cam4_thread.start()

    if cams['cam5'].get("Enabled"):
        cam5_thread = QThread()
        cam5_worker = CameraWorker('cam5')
        cam5_worker.moveToThread(cam5_thread)
        cam5_thread.started.connect(cam5_worker.work)
        cam5_worker.changeCamPixmap.connect(ui.receive_frame)
        ui.ui.recordButton.clicked.connect(cam5_worker.toggle_record)
        cam5_worker.record_signal.connect(ui.toggle_record)
        ui.ui.screenshotButton.clicked.connect(cam5_worker.screenshot)
        cam5_thread.start()

    ui.ui.configurationsButton.clicked.connect(ui.configurationsBackEnd.show)
    ui.ui.timerPlayButton.clicked.connect(ui.startCircularTimer)
    ui.ui.timerRestartButton.clicked.connect(ui.restartCircularTimer)
    ui.ui.timerPauseButton.clicked.connect(ui.stopCircularTimer)

    ui.configurationsBackEnd.ui.cancelButton.clicked.connect(ui.configurationsBackEnd.close)
    ui.configurationsBackEnd.ui.okButton.clicked.connect(ui.configurationsBackEnd.modify_cameras)
    ui.configurationsBackEnd.ui.okButton.clicked.connect(ui.configurationsBackEnd.close)
    ui.configurationsBackEnd.ui.applyButton.clicked.connect(ui.configurationsBackEnd.modify_cameras)

    ros_node.message_received.connect(ui.show_rov_stats)
    ui.show()
    sys.exit(app.exec_())
