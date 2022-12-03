import os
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
        self.fourcc = cv2.VideoWriter_fourcc(*'XVID')
        self.out=None
        self.record=False


    def initialize(self):
        self.cap = cv2.VideoCapture(self.address)


    def get_frame(self):
        try:
            ret =self.cap.read()
            if self.record:
                 self.out.write(ret[1])
            return ret
        except cv2.error:
            return False, None

    def toggle_record(self):
        if self.record:
            self.out.release()
            self.record=False
            return
        self.record=True
        all_subdirs=self.all_subdirs_of(b='Resources/Data/')
        latest_subdir = max(all_subdirs, key=os.path.getmtime)
        self.out = cv2.VideoWriter(latest_subdir +"/"+ self.cam_name + ".mp4v", self.fourcc, 30,    (int(self.cap.get(3)), int(self.cap.get(4))))



    def close(self):
        self.cap.release()

    def restart(self):
        self.close()
        time.sleep(2)
        self.initialize()

    def all_subdirs_of(self,b='.'):
        result = []
        for d in os.listdir(b):
            bd = os.path.join(b, d)
            if os.path.isdir(bd): result.append(bd)
        return result

    def __str__(self):
        return f"{self.cam_name} Camera"
