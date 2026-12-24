import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult


class GezginNode(Node):

    def __init__(self):
        super().__init__('gezgin_node')

        self.declare_parameter('wp1', [2.016, 2.471, 0.0])
        self.declare_parameter('wp2', [3.779, 0.981, 0.0])
        self.declare_parameter('wp3', [2.429, -1.312, 0.0])
        self.declare_parameter('wp4', [1.598, 1.010, 0.0])
        self.declare_parameter('wp5', [0.311, -0.596, 0.0])

        self.navigator = BasicNavigator()

    def navigate(self):
        waypoints = []

        for i in range(1, 6):
            values = self.get_parameter(f'wp{i}').value

            goal = PoseStamped()
            goal.header.frame_id = 'map'
            goal.header.stamp = self.navigator.get_clock().now().to_msg()

            goal.pose.position.x = float(values[0])
            goal.pose.position.y = float(values[1])

            goal.pose.orientation.z = 0.0
            goal.pose.orientation.w = 1.0

            waypoints.append(goal)

        self.navigator.waitUntilNav2Active()

        for i, goal in enumerate(waypoints, start=1):
            self.get_logger().info(f'WP{i} hedefine gidiliyor...')

            self.navigator.goToPose(goal)

            while not self.navigator.isTaskComplete():
                feedback = self.navigator.getFeedback()

            result = self.navigator.getResult()

            if result == TaskResult.SUCCEEDED:
                self.get_logger().info(f'WP{i}: Basariyla ulasildi!')
            elif result == TaskResult.CANCELED:
                self.get_logger().warning(f'WP{i}: Gorev iptal edildi.')
            else:
                self.get_logger().error(f'WP{i}: Hedefe ulasilamadi.')

        self.get_logger().info('Tum hedefler tamamlandi.')


def main(args=None):
    rclpy.init(args=args)

    node = GezginNode()

    try:
        node.navigate()
    except KeyboardInterrupt:
        pass
    finally:
        node.navigator.lifecycleShutdown()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
