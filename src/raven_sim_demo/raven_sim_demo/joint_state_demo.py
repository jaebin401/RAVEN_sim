import math
import time

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState


JOINT_NAMES = [
    'shoulder_Joint',
    'upperArm_Joint',
    'foreArm_Joint',
]

POSES = [
    ('Home', [0.0, 0.0, 0.0]),
    ('Shoulder positive', [math.radians(45.0), 0.0, 0.0]),
    ('Shoulder negative', [math.radians(-45.0), 0.0, 0.0]),
    ('Home', [0.0, 0.0, 0.0]),
    ('Upper arm', [0.0, math.radians(-45.0), 0.0]),
    ('Forearm', [0.0, 0.0, math.radians(45.0)]),
    ('Coordinated', [
        math.radians(30.0),
        math.radians(-55.0),
        math.radians(65.0),
    ]),
    ('Home', [0.0, 0.0, 0.0]),
]


def quintic_smoothstep(value):
    value = min(max(value, 0.0), 1.0)
    return value ** 3 * (10.0 + value * (-15.0 + 6.0 * value))


class JointStateDemo(Node):

    def __init__(self):
        super().__init__('raven_joint_state_demo')
        publish_rate_hz = self.declare_parameter(
            'publish_rate_hz', 50.0).value
        self.transition_seconds = self.declare_parameter(
            'transition_seconds', 4.0).value
        self.hold_seconds = self.declare_parameter(
            'hold_seconds', 1.0).value
        if publish_rate_hz <= 0.0 or publish_rate_hz > 200.0:
            raise ValueError('publish_rate_hz must be in range (0, 200]')
        if self.transition_seconds <= 0.0 or self.hold_seconds < 0.0:
            raise ValueError('invalid transition or hold duration')

        self.publisher = self.create_publisher(
            JointState, '/joint_states', 10)
        self.timer = self.create_timer(
            1.0 / publish_rate_hz, self.publish_state)
        self.pose_index = 1
        self.start_position = list(POSES[0][1])
        self.segment_started_at = time.monotonic()
        self.get_logger().info(
            'Publishing open-loop RAVEN visualization at '
            f'{publish_rate_hz:.1f} Hz')

    def publish_state(self):
        now = time.monotonic()
        elapsed = now - self.segment_started_at
        goal_name, goal = POSES[self.pose_index]
        if elapsed < self.transition_seconds:
            blend = quintic_smoothstep(
                elapsed / self.transition_seconds)
            position = [
                start + blend * (target - start)
                for start, target in zip(self.start_position, goal)
            ]
        else:
            position = list(goal)
            if elapsed >= self.transition_seconds + self.hold_seconds:
                self.start_position = list(goal)
                self.pose_index = (self.pose_index + 1) % len(POSES)
                self.segment_started_at = now
                self.get_logger().info(
                    f'Next visualization pose: '
                    f'{POSES[self.pose_index][0]}')

        message = JointState()
        message.header.stamp = self.get_clock().now().to_msg()
        message.name = JOINT_NAMES
        message.position = position
        self.publisher.publish(message)


def main(args=None):
    rclpy.init(args=args)
    node = JointStateDemo()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
