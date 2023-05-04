from enum import Enum
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import QDialog

from Resources.Files.JsonConfigFile import jsonConfigObject
from Views.Configurations import ConfigurationsWindow


class Cameras(Enum):
    right = 1
    left = 2
    cam3 = 3
    cam4 = 4
    cam5 = 5


class Configurations(QDialog):
    cfg_window_clicked = pyqtSignal()

    def __init__(self, parent=None):
        QDialog.__init__(self, parent)
        self.ui = ConfigurationsWindow()
        self.ui.setupUi(self)
        self.numberOfCameras=2
        self.cams = jsonConfigObject.get_cameras()
        self.labels_list = [self.ui.cam1LineEdit, self.ui.cam2LineEdit, self.ui.cam3LineEdit,
                            self.ui.cam4LineEdit, self.ui.cam5LineEdit]
        self.checkbox_list = [self.ui.cam1CheckBox, self.ui.cam2CheckBox, self.ui.cam3CheckBox, self.ui.cam4CheckBox,
                              self.ui.cam5CheckBox]

    def show_cameras_cfg(self):
        for i in range(self.numberOfCameras):
            self.labels_list[i].setText(str(self.cams[Cameras(i + 1).name]["Address"]))
            self.checkbox_list[i].setChecked(self.cams[Cameras(i + 1).name]["Enabled"])

    def modify_cameras(self):
        for i in range(self.numberOfCameras):
            jsonConfigObject.modify_cameras(Cameras(i + 1).name, "Enabled", self.checkbox_list[i].isChecked())
            if self.labels_list[i].text().isdigit():
                jsonConfigObject.modify_cameras(Cameras(i + 1).name, "Address", int(self.labels_list[i].text()))
            else:
                jsonConfigObject.modify_cameras(Cameras(i + 1).name, "Address", self.labels_list[i].text())
        jsonConfigObject.save_file()

    def show(self) -> None:
        super(Configurations, self).show()
        self.cfg_window_clicked.emit()
        self.show_cameras_cfg()
