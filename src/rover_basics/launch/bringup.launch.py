from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='rover_basics',
            executable='mode_server',
            name='mode_server',
        ),
        Node(
            package='rover_basics',
            executable='battery_node',
            name='battery_node',
        ),
    ])
