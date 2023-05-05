from PyQt5.QtCore import QThread, pyqtSignal
# from sensor_msgs.msg import Joy
# from std_msgs.msg import Int16
# from rclpy.node import Node
# import rclpy
import os


class RosThread(QThread):
    message_received = pyqtSignal(dict)

    def _init_(self):
        super()._init_()
        self.joy_node = None


    # def run(self):
    #     rclpy.init()
    #     self.joy_node = rclpy.create_node("gui_state")
    #     self.gui_state = {'horizontal_motion': "None", 'vertical_motion': "None", 'speed': 0, 'is_pump_on': False,
    #                       'leakage': False}
    #     self.lateral_speeds = [25, 50, 70]
    #     self.rot_speeds = [20, 40, 60]
    #     self.vertical_speeds = [50, 70, 80]
    #     self.current_speed = 0
    #     self.rot_flag = False
    #     self.select_state = 0
    #
    #     # Subscribe to a topic and receive messages
    #     def mapper_callback(msg):
    #         self.map_keys(msg)
    #         self.get_state()
    #         self.message_received.emit(self.gui_state)
    #
    #     def leak_callback(msg):
    #         # the leakage sensor is here
    #         pass
    #
    #     self.joy_node.create_subscription(Joy, 'joy', mapper_callback, 10)
    #     self.joy_node.create_subscription(Int16, 'leakage', leak_callback, 10)
    #
    #     rclpy.spin(self.joy_node)
    #
    # def get_state(self):
    #     if self.keys_mapped['LV_stick'] > 80:
    #         self.gui_state['horizontal_motion'] = 'forward'
    #         self.rot_flag = False
    #     elif self.keys_mapped['LV_stick'] < -80:
    #         self.gui_state['horizontal_motion'] = 'backward'
    #         self.rot_flag = False
    #     elif self.keys_mapped['LH_stick'] > 80:
    #         self.gui_state['horizontal_motion'] = 'right'
    #         self.rot_flag = False
    #     elif self.keys_mapped['LH_stick'] < -80:
    #         self.gui_state['horizontal_motion'] = 'left'
    #         self.rot_flag = False
    #     elif self.keys_mapped['RH_stick'] > 80:
    #         self.gui_state['horizontal_motion'] = 'rotate_right'
    #         self.rot_flag = True
    #     elif self.keys_mapped['RH_stick'] < -80:
    #         self.gui_state['horizontal_motion'] = 'rotate_left'
    #         self.rot_flag = True
    #     else:
    #         self.gui_state['horizontal_motion'] = None
    #
    #     if self.keys_mapped['R2'] > 80:
    #         self.gui_state['vertical_motion'] = 'up'
    #     elif self.keys_mapped['L2'] > 80:
    #         self.gui_state['vertical_motion'] = 'down'
    #     else:
    #         self.gui_state['vertical_motion'] = None
    #
    #     if self.gui_state['horizontal_motion'] is not None and not self.rot_flag:
    #         self.gui_state['speed'] = self.lateral_speeds[self.current_speed]
    #     elif self.gui_state['horizontal_motion'] is not None:
    #         self.gui_state['speed'] = self.rot_speeds[self.current_speed]
    #     elif self.gui_state['vertical_motion'] is not None:
    #         self.gui_state['speed'] = self.vertical_speeds[self.current_speed]
    #     else:
    #         self.gui_state['speed'] = 0
    #
    #     if self.keys_mapped['R2'] > 80:
    #         self.gui_state['vertical_motion'] = 'up'
    #         self.gui_state['speed'] = self.vertical_speeds[self.current_speed]
    #     elif self.keys_mapped['L2'] > 80:
    #         self.gui_state['vertical_motion'] = 'down'
    #         self.gui_state['speed'] = self.vertical_speeds[self.current_speed]
    #     else:
    #         self.gui_state['vertical_motion'] = None
    #
    #     if self.keys_mapped['R1'] == 1:
    #         self.current_speed += 1
    #         if self.current_speed > 2:
    #             self.current_speed = 2
    #     if self.keys_mapped['L1'] == 1:
    #         self.current_speed -= 1
    #         if self.current_speed < 0:
    #             self.current_speed = 0
    #
    #     # check if the node exists, so that the pump state is always accurate
    #     ros_nodes = str(os.popen('ros2 node list').read())
    #     if 'a_aux_mcu' in ros_nodes:
    #         if self.keys_mapped['select'] == 1 and self.select_state == 0:
    #             self.select_state = 1
    #         elif self.select_state == 1:
    #             self.select_state = 0
    #             self.gui_state['is_pump_on'] = not self.gui_state['is_pump_on']
    #     else:
    #         self.gui_state['is_pump_on'] = False
    #
    # def map_keys(self, joy_input):
    #     left_stick_h = int(joy_input._axes[0] * 100) * -1
    #     left_stick_v = int(joy_input._axes[1] * 100)
    #     right_stick_h = int(joy_input._axes[3] * 100) * -1
    #     right_stick_v = int(joy_input._axes[4] * 100)
    #     left_trig = int(self.translate(joy_input._axes[2] * 100, 100, -100, 0, 100))
    #     right_trig = int(self.translate(joy_input._axes[5] * 100, 100, -100, 0, 100))
    #
    #     self.keys_mapped = {'L1': joy_input._buttons[4], 'R1': joy_input._buttons[5],
    #                         'L2': left_trig, 'R2': right_trig,
    #                         'L3': joy_input._buttons[9], 'R3': joy_input._buttons[10],
    #                         'LV_stick': left_stick_v, 'RV_stick': right_stick_v,
    #                         'LH_stick': left_stick_h, 'RH_stick': right_stick_h,
    #                         'select': joy_input._buttons[6]
    #                         }
    #
    # def translate(self, value, leftMin, leftMax, rightMin, rightMax):
    #     leftSpan = leftMax - leftMin
    #     rightSpan = rightMax - rightMin
    #     valueScaled = float(value - leftMin) / float(leftSpan)
    #     return rightMin + (valueScaled * rightSpan)
    #
    # def shutdown(self):
    #     if self.node is not None:
    #         self.node.destroy_node()
    #         rclpy.shutdown()