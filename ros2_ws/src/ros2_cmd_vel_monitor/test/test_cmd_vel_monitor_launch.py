import unittest

import launch
import launch_ros.actions
import launch_testing.actions
from launch_testing_ros import WaitForTopics


def generate_test_description():
    return launch.LaunchDescription([
        launch_ros.actions.Node(
            package='ros2_cmd_vel_monitor',
            executable='cmd_vel_monitor',
            output='screen',
        ),
        launch_testing.actions.ReadyToTest(),
    ])


class TestCmdVelMonitor(unittest.TestCase):

    def test_publishes_activity(self):
        with WaitForTopics(
            [('/cmd_vel_activity', 'std_msgs/msg/String')], timeout=15
        ):
            pass
