#! /usr/bin/env python3
#run this version for this program

"""
    Description:
        This node publishes "Hello World" periodically to a topic

    topic: py_example_topic, std_msgs/String
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPyPublisher(Node):
    """
    
    """
    def __init__(self):
        super().__init__('minimal_py_publisher')
        self.publisher_1 = self.create_publisher(String, '/py_example_topic', 10) # 10 is the queue size
        
        timer_period = 0.5
        self.timer = self.create_timer(timer_period, self.timer_callback)

        self.i = 0  # counter variable
    
    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World: %d' % self.i

        # publishing the message
        self.publisher_1.publish(msg)
        
        self.get_logger().info('Publishing: "%s"' % msg.data)

        self.i = self.i + 1


def main(args = None):
    # main function to start the ROS2 node
    rclpy.init(args = args)

    #create an instance of the publisher node
    minimal_py_publisher = MinimalPyPublisher()
    rclpy.spin(minimal_py_publisher)

    #Destroying the node when done
    minimal_py_publisher.destroy_node()

    rclpy.shutdown()

if __name__ == '__main__':
    main()
        