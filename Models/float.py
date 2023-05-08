from PyQt5.QtCore import QObject, pyqtSignal, pyqtSlot
import time
class Float(QObject):
    float_messages = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        print("Float Initialized")





    @pyqtSlot()
    def do_work(self):
        while(True):
            # self.float_messages.emit("test")
            time.sleep(2)
