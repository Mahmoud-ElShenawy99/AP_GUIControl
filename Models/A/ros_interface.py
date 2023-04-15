from PyQt5.QtCore import QThread, pyqtSignal
import rclpy

class RosThread(QThread):
    message_received = pyqtSignal(str)

    def _init_(self):
        super()._init_()
        self.node = None

    def run(self):
        rclpy.init()
        self.node = rclpy.create_node('my_node')

        # Subscribe to a topic and receive messages
        def callback(msg):
            self.message_received.emit(msg.data)

        self.node.create_subscription(String, 'my_topic', callback, 10)

        # Start the ROS event loop
        rclpy.spin(self.node)

    def shutdown(self):
        if self.node is not None:
            self.node.destroy_node()
            rclpy.shutdown()