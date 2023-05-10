from PyQt5.QtCore import QThread, pyqtSignal
from std_msgs.msg import Empty
from rclpy.node import Node
import rclpy

class PIDRosThread(QThread):
    def _init_(self):
        super()._init_()
        self.pid_toggler_node = None

    def run(self):
        self.pid_toggler_node = rclpy.create_node("pid_toggler")
        self.pid_toggler_node = self.pid_toggler_node.create_publisher(Empty, 'pid_toggle', 10)

    def shutdown(self):
        if self.node is not None:
            self.node.destroy_node()
            rclpy.shutdown()

    def toggle_pid(self):
        msg = Empty()
        self.pid_toggler_node.publish(msg)
