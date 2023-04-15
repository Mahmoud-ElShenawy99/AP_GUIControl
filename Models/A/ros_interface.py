from PyQt5.QtCore import QThread, pyqtSignal
from sensor_msgs.msg import Joy
from rclpy.node import Node
import rclpy

class RosThread(QThread):
    message_received = pyqtSignal(dict)

    def _init_(self):
        super()._init_()
        self.joy_node = None
        self.keys_mapped = {}
        self.speed_levels = []
        self.gui_state = {}
        # self.joy_reader = self.create_subscription(Joy, 'joy', self.mapper_callback, 10)

    def run(self):
        rclpy.init()
        self.joy_node = rclpy.create_node("gui_state")
        self.gui_state = {'horizontal_motion': None, 'vertical_motion': None, 'speed': 'slow'}
        self.speed_levels = ['slow', 'medium', 'fast']
        self.current_speed = 0
        # Start the ROS event loop
        # print("I RUN NOW MOHA")

    # Subscribe to a topic and receive messages
        def mapper_callback(msg):
            self.map_keys(msg)
            self.get_state()
            print(self.gui_state)
            self.message_received.emit(self.keys_mapped)

        self.joy_node.create_subscription(Joy, 'joy', mapper_callback, 10)

        rclpy.spin(self.joy_node)

    def get_state(self):
        if self.keys_mapped['LV_stick'] > 80:
            self.gui_state['horizontal_motion'] = 'forward'
        elif self.keys_mapped['LV_stick'] < -80:
            self.gui_state['horizontal_motion'] = 'backward'
        elif self.keys_mapped['LH_stick'] > 80:
            self.gui_state['horizontal_motion'] = 'right'
        elif self.keys_mapped['LH_stick'] < -80:
            self.gui_state['horizontal_motion'] = 'left'
        elif self.keys_mapped['RH_stick'] > 80:
            self.gui_state['horizontal_motion'] = 'rotate_right'
        elif self.keys_mapped['RH_stick'] < -80:
            self.gui_state['horizontal_motion'] = 'rotate_left'
        else:
            self.gui_state['horizontal_motion'] = None

        if self.keys_mapped['R2'] > 80:
            self.gui_state['vertical_motion'] = 'up'
        elif self.keys_mapped['L2'] > 80:
            self.gui_state['vertical_motion'] = 'down'
        else:
            self.gui_state['vertical_motion'] = None
        
        if self.keys_mapped['R1'] == 1:
            self.current_speed += 1
            if self.current_speed > 2:
                self.current_speed = 2
        if self.keys_mapped['L1'] == 1:
            self.current_speed -= 1
            if self.current_speed < 0:
                self.current_speed = 0
        self.gui_state['speed'] = self.speed_levels[self.current_speed]
        

    def map_keys(self, joy_input):
        left_stick_h = int(joy_input._axes[0] * 100) * -1
        left_stick_v = int(joy_input._axes[1] * 100)
        right_stick_h = int(joy_input._axes[3] * 100) * -1
        right_stick_v = int(joy_input._axes[4] * 100)
        left_trig = int(self.translate(joy_input._axes[2] * 100, 100, -100, 0, 100))
        right_trig = int(self.translate(joy_input._axes[5] * 100, 100, -100, 0, 100))

        self.keys_mapped = {'L1': joy_input._buttons[4], 'R1': joy_input._buttons[5],  
                            'L2': left_trig,             'R2': right_trig,             
                            'L3': joy_input._buttons[9], 'R3': joy_input._buttons[10],
                            'LV_stick': left_stick_v,    'RV_stick': right_stick_v,    
                            'LH_stick': left_stick_h,    'RH_stick': right_stick_h
                            }
        
    def translate(self, value, leftMin, leftMax, rightMin, rightMax):
        leftSpan = leftMax - leftMin
        rightSpan = rightMax - rightMin
        valueScaled = float(value - leftMin) / float(leftSpan)
        return rightMin + (valueScaled * rightSpan)

    def shutdown(self):
        if self.node is not None:
            self.node.destroy_node()
            rclpy.shutdown()