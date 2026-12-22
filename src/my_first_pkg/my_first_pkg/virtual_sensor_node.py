import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Range


class VirtualSensorNode(Node):
    def __init__(self):
        super().__init__('virtual_sensor_node')
        self.publisher_ = self.create_publisher(Range, 'front_range', 10)
        self.timer = self.create_timer(0.5, self.timer_callback)
        # テスト用の仮想距離シナリオ（m）：近づいて → 危険域 → 離れる を繰り返す
        self.distances = [1.2, 1.0, 0.7, 0.5, 0.3, 0.2, 0.5, 0.9]
        self.index = 0

    def timer_callback(self):
        msg = Range()
        # 標準センサー型らしく Header（時刻・座標フレーム名）とセンサー仕様を詰める
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'front_sensor'
        msg.radiation_type = Range.ULTRASOUND
        msg.field_of_view = 0.26  # 約15度 (rad)
        msg.min_range = 0.02      # 最小計測距離 (m)
        msg.max_range = 4.00      # 最大計測距離 (m)
        msg.range = self.distances[self.index]

        self.publisher_.publish(msg)
        self.get_logger().info(f'仮想センサー送信: 距離 = {msg.range:.2f} m')

        self.index = (self.index + 1) % len(self.distances)


def main(args=None):
    rclpy.init(args=args)
    node = VirtualSensorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()