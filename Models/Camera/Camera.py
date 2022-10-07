import cv2
import time

from Resources.Files.JsonConfigFile import jsonConfigObject


class Camera:
    def __init__(self, cam_name):
        self.cap = None
        self.cam_name = cam_name
        self.address = jsonConfigObject.get_cameras().get(cam_name).get("Address")
        self.frame_width = None
        self.frame_height = None

    def initialize(self):
        self.cap = cv2.VideoCapture(self.address)

    def get_frame(self):
        try:
            return self.cap.read()
        except cv2.error:
            return False, None

    def close(self):
        self.cap.release()

    def restart(self):
        self.close()
        time.sleep(2)
        self.initialize()

    def __str__(self):
        return f"{self.cam_name} Camera"
