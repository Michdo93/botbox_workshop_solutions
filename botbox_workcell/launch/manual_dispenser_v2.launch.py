#!/usr/bin/python3
from launch import LaunchDescription
from launch_ros.actions import Node

from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch.actions import OpaqueFunction


def launch_setup(context, *args, **kwargs):
    ####### DATA INPUT ##########
    # This is to access the argument variables. Otherwise we cant access the values
    hri_name_raw = LaunchConfiguration('hri_station_name')
    hri_station_name = hri_name_raw.perform(context)
    name_node = hri_station_name + "_manual_dispenser_v2_node"

    node_obj = Node(package='botbox_workcell',
                    executable='manual_dispenser_v2.py',
                    name=name_node,
                    arguments=["-hri_station_name", hri_name_raw],
                    )


    return [node_obj]

def generate_launch_description(): 

    hri_station_name_arg = DeclareLaunchArgument('hri_station_name', default_value='station_X')

    return LaunchDescription([
        hri_station_name_arg,
        OpaqueFunction(function = launch_setup)
        ])