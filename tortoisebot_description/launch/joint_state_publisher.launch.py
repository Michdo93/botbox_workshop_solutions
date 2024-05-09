from launch import LaunchDescription
from launch_ros.actions import Node

from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch.actions import OpaqueFunction

def launch_setup(context, *args, **kwargs):
    robot_name = LaunchConfiguration('robot_name').perform(context)
    use_sim_time = LaunchConfiguration('use_sim_time').perform(context) == 'True'  # Assuming 'use_sim_time' is passed as a string and needs conversion to bool

    robot_description_topic_name = "/" + robot_name + "_robot_description"
    joint_state_topic_name = "/joint_states"

    joint_state_publisher_node = Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        name='joint_state_publisher',
        parameters=[{'use_sim_time': use_sim_time}],
        remappings=[("/robot_description", robot_description_topic_name),
                    ("/joint_states", joint_state_topic_name)],
    )

    return [joint_state_publisher_node]

def generate_launch_description():
    robot_name_arg = DeclareLaunchArgument('robot_name', default_value='deepmind_bot1')
    use_sim_time_arg = DeclareLaunchArgument('use_sim_time', default_value='False')  # Ensure this is a string and matches how you evaluate it in launch_setup

    return LaunchDescription([
        robot_name_arg,
        use_sim_time_arg,
        OpaqueFunction(function=launch_setup)
    ])
