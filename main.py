import sys
from PyQt5 import QtWidgets
from PyQt5.QtCore import QThread

from Models.Camera.CameraWorker import CameraWorker
from Resources.Files.ICONS import ICONS
from Views.ControlGuiBackend import ControlGui
from Resources.Files.JsonConfigFile import jsonConfigObject

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    ui = ControlGui()
    ICONS.load()
    cams = jsonConfigObject.get_cameras()
    cam_workers = list()


    if cams['plan'].get("Enabled"):
        cam1_thread = QThread()
        cam1_worker = CameraWorker('plan')
        cam1_worker.moveToThread(cam1_thread)
        cam1_thread.started.connect(cam1_worker.work)
        cam1_worker.changeCamPixmap.connect(ui.receive_frame)
        cam1_thread.start()

    if cams['front'].get("Enabled"):
        cam2_thread = QThread()
        cam2_worker = CameraWorker('front')
        cam2_worker.moveToThread(cam2_thread)
        cam2_thread.started.connect(cam2_worker.work)
        cam2_worker.changeCamPixmap.connect(ui.receive_frame)
        cam2_thread.start()

    if cams['cam3'].get("Enabled"):
        cam3_thread = QThread()
        cam3_worker = CameraWorker('third')
        cam3_worker.moveToThread(cam3_thread)
        cam3_thread.started.connect(cam3_worker.work)
        cam3_worker.changeCamPixmap.connect(ui.receive_frame)
        cam3_thread.start()

    if cams['cam4'].get("Enabled"):
        cam4_thread = QThread()
        cam4_worker = CameraWorker('fourth')
        cam4_worker.moveToThread(cam4_thread)
        cam4_thread.started.connect(cam4_worker.work)
        cam4_worker.changeCamPixmap.connect(ui.receive_frame)
        cam4_thread.start()

    if cams['cam5'].get("Enabled"):
        cam5_thread = QThread()
        cam5_worker = CameraWorker('fifth')
        cam5_worker.moveToThread(cam5_thread)
        cam5_thread.started.connect(cam5_worker.work)
        cam5_worker.changeCamPixmap.connect(ui.receive_frame)
        cam5_thread.start()

    ui.ui.configurationsButton.clicked.connect(ui.configurationsBackEnd.show)
    ui.configurationsBackEnd.ui.cancelButton.clicked.connect(ui.configurationsBackEnd.close)
    ui.configurationsBackEnd.ui.okButton.clicked.connect(ui.configurationsBackEnd.modify_cameras)
    ui.configurationsBackEnd.ui.okButton.clicked.connect(ui.configurationsBackEnd.close)
    ui.configurationsBackEnd.ui.applyButton.clicked.connect(ui.configurationsBackEnd.modify_cameras)

    ui.show()
    sys.exit(app.exec_())
