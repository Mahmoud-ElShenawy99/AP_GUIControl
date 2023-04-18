from PyQt5.QtCore import QObject, pyqtSignal, pyqtSlot
from PyQt5.QtCore import QTimer
from numpy.core.multiarray import ndarray

from Models.Camera.Camera import Camera


class CameraWorker(QObject):
    changeCamPixmap = pyqtSignal(ndarray, str)  # a signal that emits a QImage.
    cam_disconnected = pyqtSignal(str)
    record_signal=pyqtSignal()

    def __init__(self, cam_name, fps=50):
        super().__init__()
        self.cam_name = cam_name
        self._fps = fps
        self._connected = True


    def work(self):
        self._timer = QTimer()
        self._timer.timeout.connect(self._do_work)
        self.camera = Camera(self.cam_name)

        self.camera.initialize()
        self.start()

    def start(self):
        self._timer.start(1000 // self._fps)

    def stop(self):
        self._timer.stop()

    def toggle_record(self):
        self.camera.toggle_record()
        self.record_signal.emit()

    def screenshot(self):
        self.camera.screen_shot()


    @pyqtSlot()
    def _do_work(self):
        self._connected, frame = self.camera.get_frame()
        if self._connected:
            self.changeCamPixmap.emit(frame, self.cam_name)
        else:
            self.cam_disconnected.emit(self.cam_name)
            self.camera.restart()
            self.camera.initialize()
