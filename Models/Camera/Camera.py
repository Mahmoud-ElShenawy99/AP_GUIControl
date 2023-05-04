import os
from datetime import datetime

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
        self.frame=None


    def initialize(self):
        self.cap = cv2.VideoCapture(self.address)



    def get_frame(self):
        try:
            self.frame =self.cap.read()
            if self.record:
                 self.out.write(cv2.rotate(self.frame[1],cv2.ROTATE_180))
            return self.frame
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
        self.out = cv2.VideoWriter(latest_subdir +"/"+ self.cam_name + ".avi", self.fourcc, 30,    (int(self.cap.get(3)), int(self.cap.get(4))))

    def screen_shot(self):
        if self.frame[0]:
            print("Screen Shot Saved")
            all_subdirs=self.all_subdirs_of(b='Resources/Data/')
            latest_subdir = max(all_subdirs, key=os.path.getmtime)
            cv2.imwrite(latest_subdir+"/%s.jpg" % datetime.now().strftime("%d-%m-%y %H'%M'%S"),self.frame[1])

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
