import cv2

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtWidgets import QLabel




def set_label_img(image, label: QLabel):
    if image is None or label is None or image == []:
        return
    h, w, c = image.shape
    bytes_per_line = c * w
    frame = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    q_img = QImage(frame.data, w, h, bytes_per_line, QImage.Format_RGB888)
    label.setPixmap(QPixmap(q_img).scaled(label.width() - 5, label.height() - 5, Qt.KeepAspectRatio))


