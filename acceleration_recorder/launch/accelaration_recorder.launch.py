from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration
from launch.actions import DeclareLaunchArgument
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    default_config = os.path.join(
        get_package_share_directory('accelaration_recorder'),
        'config',
        'config.yaml'
    )

    config_file_arg = DeclareLaunchArgument(
        'config_file',
        default_value=default_config,
        description='Path to config.yaml for acceleration_recorder'
    )

    node = Node(
        package='acceleration_recorder',
        executable='acceleration_recorder',
        name='acceleration_recorder',
        output='screen',
        arguments=[LaunchConfiguration('config_file')]
    )

    return LaunchDescription([config_file_arg, node])

