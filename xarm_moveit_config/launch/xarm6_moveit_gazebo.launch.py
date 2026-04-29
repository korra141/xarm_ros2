#!/usr/bin/env python3
# Software License Agreement (BSD License)
#
# Copyright (c) 2021, UFACTORY, Inc.
# All rights reserved.
#
# Author: Vinman <vinman.wen@ufactory.cc> <vinman.cub@gmail.com>

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    hw_ns = LaunchConfiguration('hw_ns', default='xarm')
    add_realsense_d435i = LaunchConfiguration('add_realsense_d435i', default='false')
    add_d435i_links = LaunchConfiguration('add_d435i_links', default='true')
    use_gazebo_camera = LaunchConfiguration('use_gazebo_camera', default='false')
    cam1_xyz = LaunchConfiguration('cam1_xyz', default='0.692 0.001 1.17')
    cam1_rpy = LaunchConfiguration('cam1_rpy', default='0 1.5708 0')
    cam2_xyz = LaunchConfiguration('cam2_xyz', default='0.0 0.692 1.17')
    cam2_rpy = LaunchConfiguration('cam2_rpy', default='0 1.5708 -1.5708')

    # robot moveit gazebo launch
    # xarm_moveit_config/launch/_robot_moveit_gazebo.launch.py
    robot_moveit_gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(PathJoinSubstitution([FindPackageShare('xarm_moveit_config'), 'launch', '_robot_moveit_gazebo.launch.py'])),
        launch_arguments={
            'dof': '6',
            'robot_type': 'xarm',
            'hw_ns': hw_ns,
            'no_gui_ctrl': 'false',
            'gz_type': 'gz',
            'add_realsense_d435i': add_realsense_d435i,
            'add_d435i_links': add_d435i_links,
            'use_gazebo_camera': use_gazebo_camera,
            'cam1_xyz': cam1_xyz,
            'cam1_rpy': cam1_rpy,
            'cam2_xyz': cam2_xyz,
            'cam2_rpy': cam2_rpy,
        }.items(),
    )

    return LaunchDescription([
        DeclareLaunchArgument('hw_ns', default_value='xarm'),
        DeclareLaunchArgument('add_realsense_d435i', default_value='false'),
        DeclareLaunchArgument('add_d435i_links', default_value='true'),
        DeclareLaunchArgument('use_gazebo_camera', default_value='false'),
        DeclareLaunchArgument('cam1_xyz', default_value='0.692 0.001 1.17'),
        DeclareLaunchArgument('cam1_rpy', default_value='0 1.5708 0'),
        DeclareLaunchArgument('cam2_xyz', default_value='0.0 0.692 1.17'),
        DeclareLaunchArgument('cam2_rpy', default_value='0 1.5708 -1.5708'),
        robot_moveit_gazebo_launch,
    ])
