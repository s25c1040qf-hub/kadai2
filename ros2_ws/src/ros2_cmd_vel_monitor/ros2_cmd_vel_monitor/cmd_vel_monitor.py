# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Kanki Kuruma （来馬寛生）
"""速度指令を監視し、その状態を/cmd_vel_activityに配信するノード."""

import math

from geometry_msgs.msg import Twist
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class CmdVelMonitor(Node):
    """速度指令の状態を判定して配信するノード."""

    def __init__(self):
        """購読・配信・定期判定タイマーを初期化する."""
        super().__init__('cmd_vel_monitor')

        # 速度指令を受信
        self.subscription = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.cmd_vel_callback,
            10
        )

        # 判定結果を送信
        self.publisher = self.create_publisher(
            String,
            '/cmd_vel_activity',
            10
        )

        self.last_time = None
        self.state = 'STALE'
        self.previous_state = None

        # 1秒以上受信しなければタイムアウト
        self.timeout = 1.0

        # 0.2秒ごとに確認
        self.timer = self.create_timer(
            0.2,
            self.timer_callback
        )

        self.get_logger().info(
            'CmdVel Monitor started'
        )

    def cmd_vel_callback(self, msg):
        """受信したTwistから現在の状態を判定する."""
        self.last_time = self.get_clock().now()

        velocities = [
            msg.linear.x,
            msg.linear.y,
            msg.linear.z,
            msg.angular.x,
            msg.angular.y,
            msg.angular.z
        ]

        if not all(math.isfinite(v) for v in velocities):
            self.state = 'INVALID'
            return

        linear_speed = math.sqrt(
            msg.linear.x ** 2 +
            msg.linear.y ** 2 +
            msg.linear.z ** 2
        )

        angular_speed = math.sqrt(
            msg.angular.x ** 2 +
            msg.angular.y ** 2 +
            msg.angular.z ** 2
        )

        if linear_speed > 0.01 or angular_speed > 0.01:
            self.state = 'MOVING'
        else:
            self.state = 'IDLE'

    def timer_callback(self):
        """一定周期で状態を判定し、変化時のみログを出して配信する."""
        now = self.get_clock().now()

        if self.last_time is None:
            current_state = 'STALE'

        else:
            elapsed = (
                now - self.last_time
            ).nanoseconds / 1e9

            if elapsed < 0 or elapsed > self.timeout:
                current_state = 'STALE'
            else:
                current_state = self.state

        msg = String()
        msg.data = current_state

        self.publisher.publish(msg)

        if current_state != self.previous_state:
            self.get_logger().info(
                f'State: {current_state}'
            )

            self.previous_state = current_state


def main(args=None):
    """ノードを起動してスピンする."""
    rclpy.init(args=args)

    node = CmdVelMonitor()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
