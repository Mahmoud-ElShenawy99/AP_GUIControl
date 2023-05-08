import os

from PyQt5.QtCore import QObject, pyqtSignal, pyqtSlot
import time
import subprocess
import platform    # For getting the operating system name
import subprocess  # For executing a shell command

from Resources.Files.JsonConfigFile import jsonConfigObject


class SystemTest(QObject):
    pi_is_connected_signal = pyqtSignal(bool)


    def __init__(self):
        super().__init__()
        print("System Initialzed")
        self.raspberrypi_IP = jsonConfigObject.get_raspberryPI()["Address"]
        print(self.raspberrypi_IP)

    @pyqtSlot()
    def ping_PI(self):
        while(True):
            print("ping")
            param = '-n' if platform.system().lower() == 'windows' else '-c'
            # Building the command. Ex: "ping -c 1 google.com"
            command = ['ping', param, '1', self.raspberrypi_IP]
            result=subprocess.call(command)
            if result == 0:
                print("Connected")
                self.pi_is_connected_signal.emit(True)
            else:
                print("npt")
                self.pi_is_connected_signal.emit(False)
            time.sleep(1)

    def test_motion(self):
        while(True):
            print("test motion")

    def test_auxilary(self):
        while(True):
          print("test_Aux")