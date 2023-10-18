import os

from PyQt5.QtCore import QObject, pyqtSignal, pyqtSlot
import time
import subprocess
import platform    # For getting the operating system name
import subprocess  # For executing a shell command
from multiprocessing import Process


from Resources.Files.JsonConfigFile import jsonConfigObject


class SystemTest(QObject):
    pi_is_connected_signal = pyqtSignal(bool)
    motion_esp_is_connected_signal = pyqtSignal(bool)
    aux_esp_is_connected_signal = pyqtSignal(bool)



    def __init__(self):
        super().__init__()
        print("System Initialzed")
        self.raspberrypi_IP = jsonConfigObject.get_raspberryPI()["Address"]
        self.p = Process(target=self.run_ros)   
        self.first_launch = True
        print(self.raspberrypi_IP)

    @pyqtSlot()
    def test_system(self):
        while(True):
            pi_stat=self.ping_pi() 
            print(f'----------{pi_stat}---------------------------')
            if pi_stat == 0 and self.first_launch:
                self.p.start()
                self.first_launch = False
            self.pi_is_connected_signal.emit(True) if pi_stat == 0 else self.pi_is_connected_signal.emit(False)
            motion_esp,aux_esp=self.test_esp()
            self.motion_esp_is_connected_signal.emit(True) if motion_esp else self.motion_esp_is_connected_signal.emit(False)
            self.aux_esp_is_connected_signal.emit(True) if aux_esp else self.aux_esp_is_connected_signal.emit(False)

    def ping_pi(self):
        # return True
        param = '-n' if platform.system().lower() == 'windows' else '-c'
        command = ['ping', param, '1','-w','1', self.raspberrypi_IP]
        return subprocess.call(command)
    
    def run_ros(self):
        print('hellooooooooooooooo')
        subprocess.run(["ros2", "launch", "controller", "startup.launch.py"])


    def test_esp(self):
        ros_nodes = str(os.popen('ros2 node list').read())
        aux=False
        motion=False
        if 'aux_esp' in ros_nodes:
            aux=True
        if 'motion_esp' in ros_nodes:
            motion=True
        return motion,aux

