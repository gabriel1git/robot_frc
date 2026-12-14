from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([

        # Inicializar Gazebo
        ExecuteProcess(
            cmd=['gz', 'sim', '-r', 'empty.sdf'],
            output='screen'
        ),

        # Carregar URDF
        Node(
            package='ros_gz_sim',
            executable='create',
            name='spawn_robot',
            arguments=[
                '-file', '/home/gabriel/onshape_export/swerve.urdf',
                '-name', 'robot_frc',
                '-z', '0.2'
            ],
            output='screen'
        ),

        # Bridge ROS 2 <-> Gazebo
        Node(
            package='ros_gz_bridge',
            executable='parameter_bridge',
            name='bridge',
            arguments=[
                '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
                '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',
                '/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry',
                '/joint_states@sensor_msgs/msg/JointState[gz.msgs.Model',
                '/imu@sensor_msgs/msg/Imu[gz.msgs.IMU'
            ],
            output='screen'
        )
    ])