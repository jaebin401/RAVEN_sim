from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def launch_nodes(context, default_rviz_path):
    urdf_path = LaunchConfiguration('urdf_path').perform(context)
    use_joint_state_gui = LaunchConfiguration('use_joint_state_gui')
    with open(urdf_path, 'r', encoding='utf-8') as urdf_file:
        robot_description = urdf_file.read()

    return [
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': robot_description}]
        ),
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            output='screen',
            condition=IfCondition(use_joint_state_gui),
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            output='screen',
            arguments=['-d', default_rviz_path],
        ),
    ]


def generate_launch_description():
    pkg_share = get_package_share_directory('raven_description')
    default_urdf_path = f'{pkg_share}/urdf/RAVEN.urdf'
    default_rviz_path = f'{pkg_share}/rviz/raven.rviz'

    return LaunchDescription([
        DeclareLaunchArgument(
            'urdf_path', default_value=default_urdf_path,
            description='Path to URDF file'
        ),
        DeclareLaunchArgument(
            'use_joint_state_gui', default_value='true',
            description='Start the manual joint-state slider GUI'
        ),
        OpaqueFunction(
            function=launch_nodes,
            args=[default_rviz_path],
        ),
    ])
