import rclpy
from rclpy.node import Node

from std_msgs.msg import Bool


class ObstacleSubscriber(Node):

    def __init__(self):
        super().__init__('obstacle_subscriber')

        # TODO: Create a subscriber on '/obstacle_alert' with message type Bool
        #       and bind it to self.alert_callback
        self.subscription_ = self.create_subscription(
            Bool,
            '/obstacle_alert',
            self.alert_callback,
            10
        )

        self.get_logger().info('Obstacle Subscriber node started. Listening for alerts...')

    def alert_callback(self, msg):
        # TODO: If msg.data is True, log a WARNING that an obstacle has been detected
        # TODO: If msg.data is False, log an INFO that the path is clear
        if msg.data:
            self.get_logger().warning('Obstacle detected!')
        else:
            self.get_logger().info('Path is clear.')


def main(args=None):
    rclpy.init(args=args)
    node = ObstacleSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()