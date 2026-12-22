import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Range
from geometry_msgs.msg import Twist


class ObstacleAvoidNode(Node):
    def __init__(self):
        super().__init__('obstacle_avoid_node')
        # 受信口：センサー値を受け取る
        self.subscription = self.create_subscription(
            Range,
            'front_range',
            self.range_callback,
            10,
        )
        # 送信口：速度指令を出す
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)

    def range_callback(self, msg: Range):
        cmd = Twist()
        distance = msg.range

        if distance > 0.8:
            cmd.linear.x = 0.5
            cmd.angular.z = 0.0
            state = '通常前進'
        elif distance > 0.4:
            cmd.linear.x = 0.2
            cmd.angular.z = 0.0
            state = '減速警戒'
        else:
            cmd.linear.x = 0.0
            cmd.angular.z = -0.8
            state = '停止＆右旋回回避'

        self.publisher_.publish(cmd)
        self.get_logger().info(
            f'距離 {distance:.2f} m → [{state}] '
            f'linear.x={cmd.linear.x:.1f}, angular.z={cmd.angular.z:.1f}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoidNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()