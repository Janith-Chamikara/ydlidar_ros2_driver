import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import LifecycleNode
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    share_dir = get_package_share_directory('ydlidar_ros2_driver')
    params_file_path = os.path.join(share_dir, 'params', 'ydlidar.yaml')

    params_declare = DeclareLaunchArgument(
        'params_file',
        default_value=params_file_path,
        description='Path to the ROS2 parameters file to use.')

    # TOP LIDAR (Tilted UP 45 degrees)
    lidar_top_node = LifecycleNode(
        package='ydlidar_ros2_driver',
        executable='ydlidar_ros2_driver_node',
        name='ydlidar_node',
        namespace='lidar_top',
        output='screen',
        emulate_tty=True,
        parameters=[
            {
                'port': '/dev/ttyUSB0',
                'frame_id': 'laser_top',
                'ignore_array': '',
                'baudrate': 128000,
                'lidar_type': 1,
                'device_type': 0,
                'isSingleChannel': True,
                'intensity': False,
                'intensity_bit': 0,
                'sample_rate': 5,
                'abnormal_check_count': 4,
                'fixed_resolution': True,
                'reversion': False,
                'inverted': False,
                'auto_reconnect': True,
                'support_motor_dtr': False,
                'angle_max': 180.0,
                'angle_min': -180.0,
                'range_max': 64.0,
                'range_min': 0.01,
                'frequency': 10.0,
                'invalid_range_is_inf': False,
                'debug': False
            }
        ]

    )

    # TF Args: X Y Z Yaw Pitch Roll
    # Z = 0.05 (5cm Up)
    # Pitch = -0.785 (45 deg Up)
    tf_top = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='static_tf_pub_laser_top',
        arguments=['--x', '0', '--y', '0', '--z', '0.05',
                   '--yaw', '0', '--pitch', '-0.785398', '--roll', '0',
                   '--frame-id', 'base_link', '--child-frame-id', 'laser_top']
    )

    # BOTTOM LIDAR(Tilted DOWN 45 degrees)
    lidar_bottom_node = LifecycleNode(
        package='ydlidar_ros2_driver',
        executable='ydlidar_ros2_driver_node',
        name='ydlidar_node',
        namespace='lidar_bottom',
        output='screen',
        emulate_tty=True,
        parameters=[
                {
                    'port': '/dev/ttyUSB1',
                    'frame_id': 'laser_bottom',
                    'ignore_array': '',
                    'baudrate': 128000,
                    'lidar_type': 1,
                    'device_type': 0,
                    'isSingleChannel': True,
                    'intensity': False,
                    'intensity_bit': 0,
                    'sample_rate': 5,
                    'abnormal_check_count': 4,
                    'fixed_resolution': True,
                    'reversion': False,
                    'inverted': False,
                    'auto_reconnect': True,
                    'support_motor_dtr': False,
                    'angle_max': 180.0,
                    'angle_min': -180.0,
                    'range_max': 64.0,
                    'range_min': 0.01,
                    'frequency': 10.0,
                    'invalid_range_is_inf': False,
                    'debug': False
                }
        ]

    )

    # TF Args: X Y Z Yaw Pitch Roll
    # Z = -0.05 (5cm Down below drone)
    # Pitch = 0.785 (45 deg Down)
    tf_bottom = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='static_tf_pub_laser_bottom',
        arguments=['--x', '0', '--y', '0', '--z', '-0.05',
                   '--yaw', '0', '--pitch', '0.785398', '--roll', '0',
                   '--frame-id', 'base_link', '--child-frame-id', 'laser_bottom']
    )

    return LaunchDescription([
        params_declare,
        lidar_top_node,
        tf_top,
        lidar_bottom_node,
        tf_bottom,
    ])
