import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import (
    BasicNavigator,
    TaskResult
)


class GezginNode(Node):

    def __init__(self):
        super().__init__('gezgin_node')

        # Hedef noktalar: x, y, yaw
        self.declare_parameter('wp1', [2.016, 2.471, 0.0])
        self.declare_parameter('wp2', [3.779, 0.981, 0.0])
        self.declare_parameter('wp3', [2.429, -1.312, 0.0])
        self.declare_parameter('wp4', [1.598, 1.010, 0.0])
        self.declare_parameter('wp5', [0.311, -0.596, 0.0])

        self.navigator = BasicNavigator()

    def create_goal(self, values):
        """Verilen koordinatlardan PoseStamped hedefi oluşturur."""

        goal = PoseStamped()

        goal.header.frame_id = 'map'
        goal.header.stamp = self.navigator.get_clock().now().to_msg()

        # Konum bilgileri
        goal.pose.position.x = float(values[0])
        goal.pose.position.y = float(values[1])
        goal.pose.position.z = 0.0

        # Yön bilgisini quaternion formatına dönüştürme
        yaw = float(values[2])

        goal.pose.orientation.x = 0.0
        goal.pose.orientation.y = 0.0
        goal.pose.orientation.z = math.sin(yaw / 2.0)
        goal.pose.orientation.w = math.cos(yaw / 2.0)

        return goal

    def navigate(self):
        waypoints = []

        # YAML dosyasından hedefleri al
        for i in range(1, 6):
            values = self.get_parameter(f'wp{i}').value
            goal = self.create_goal(values)
            waypoints.append(goal)

        # Nav2 sisteminin aktif olmasını bekle
        self.get_logger().info('Nav2 sisteminin aktif olmasi bekleniyor...')
        self.navigator.waitUntilNav2Active()

        successful = []
        failed = []

        # Hedeflere sırayla git
        for i, goal in enumerate(waypoints, start=1):

            self.get_logger().info(f'WP{i} hedefine gidiliyor...')

            self.navigator.goToPose(goal)

            while not self.navigator.isTaskComplete():
                self.navigator.getFeedback()

            result = self.navigator.getResult()

            if result == TaskResult.SUCCEEDED:
                self.get_logger().info(
                    f'WP{i}: Basariyla ulasildi!'
                )
                successful.append(i)

            elif result == TaskResult.CANCELED:
                self.get_logger().warning(
                    f'WP{i}: Gorev iptal edildi.'
                )
                failed.append(i)

            else:
                self.get_logger().error(
                    f'WP{i}: Hedefe ulasilamadi.'
                )
                failed.append(i)

        # Genel sonuç raporu
        self.get_logger().info('---------- GOREV RAPORU ----------')
        self.get_logger().info(
            f'Basarili hedef sayisi: {len(successful)}/5'
        )
        self.get_logger().info(
            f'Basarisiz hedef sayisi: {len(failed)}/5'
        )

        if failed:
            self.get_logger().warning(
                f'Basarisiz hedefler: {failed}'
            )
        else:
            self.get_logger().info(
                'Tum hedeflere basariyla ulasildi!'
            )


def main(args=None):
    rclpy.init(args=args)

    node = GezginNode()

    try:
        node.navigate()

    except KeyboardInterrupt:
        node.get_logger().warning('Program kullanici tarafindan durduruldu.')

    finally:
        node.navigator.lifecycleShutdown()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
