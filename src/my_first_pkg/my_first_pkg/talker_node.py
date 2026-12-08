import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class TalkerNode(Node):
    def __init__(self):
        super().__init__('talker_node')
        # (メッセージ型, トピック名, キューサイズ)
        self.publisher_ = self.create_publisher(String, 'chatter', 10)
        # 1.0秒ごとに timer_callback を呼ぶ
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.count = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Hello Topic! count={self.count}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'送信: "{msg.data}"')
        self.count += 1


def main(args=None):
    rclpy.init(args=args)
    node = TalkerNode()
    try:
        rclpy.spin(node)  # ノードを生かし続けてタイマーを回す
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()