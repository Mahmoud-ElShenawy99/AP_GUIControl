import cv2
import yaml
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtWidgets import QLabel


def configurations_loader() -> dict:
    filename = "Resources/Files/cfg.yml"
    with open(filename, 'r') as yaml_file:
        data = yaml.safe_load(yaml_file)
    return data


def configurations_dumper(data, filename):
    with open(filename, 'w') as yaml_file:
        yaml.dump(data, yaml_file, default_flow_style=False)

def set_label_img(image, label: QLabel):
    if image is None or label is None or image == []:
        return
    h, w, c = image.shape
    bytes_per_line = c * w
    frame = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    q_img = QImage(frame.data, w, h, bytes_per_line, QImage.Format_RGB888)
    label.setPixmap(QPixmap(q_img).scaled(label.width() - 5, label.height() - 5, Qt.KeepAspectRatio))

if __name__ == '__main__':
    print(configurations_loader().get("Cameras"))
