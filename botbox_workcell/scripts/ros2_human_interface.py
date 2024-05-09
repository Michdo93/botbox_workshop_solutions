#! /usr/bin/env python3

from ast import Str
import rclpy
from rclpy.node import Node

from std_msgs.msg import String
import os
from ament_index_python.packages import get_package_share_directory

import PySimpleGUI as sg
import argparse

class HRIGui(object):

    def __init__(self, function=None, mode="dispenser_ingestor", hri_station_name="station_x"):

        self.layout = []
        station_image = hri_station_name+".png"
        logo_image_path = os.path.join(
            get_package_share_directory('botbox_workcell'), 'images', station_image)

    
        if os.path.isfile(logo_image_path):
            self.layout.append([sg.Image(logo_image_path, size=(463, 442))])
        else:
            logo_image_path = os.path.join(
            get_package_share_directory('botbox_workcell'), 'images', 'boxbot_300x300.png')
            self.layout.append([sg.Image(logo_image_path, size=(300, 300))])
    
        self.layout.append([sg.Text(hri_station_name+" RMF Interface")])

        self.button_1_lable= None
        self.button_2_lable= None

        if "dispenser" in mode:
                self.button_1_lable = "LOADED"
                self.layout.append([sg.Button(self.button_1_lable)])
        if "ingestor" in mode:
                self.button_2_lable = "UNLOADED"
                self.layout.append([sg.Button(self.button_2_lable)])

        # Create the window
        self.window = sg.Window(hri_station_name, self.layout)

        self.function = lambda x: function(x)

    def __del__(self):
        self.window.close()

    def update(self):
        event, values = self.window.read(timeout=100)

        if event == self.button_1_lable:
            message = self.button_1_lable
            self.do_something(message)
        elif event == self.button_2_lable:
            message = self.button_2_lable
            self.do_something(message)
        elif event == sg.WIN_CLOSED:
            self.window.close()
            message = "close_window"
            self.do_something(message)
        else:
            message = "no_button_pressed"
            self.do_something(message)

        return event

    def do_something(self, message):
        if self.function:
            self.function(message)


class WorkCellPublisher(Node):

    def __init__(self, args):
        super().__init__('workcell_publisher')

        self.argument_parsing(args)

        self.hri_topic_name = self.args.hri_station_name + "/hri_gui_message"
        self.publisher_ = self.create_publisher(String, self.hri_topic_name, 1)
        self.hri_obj = HRIGui(self.publish_message, self.args.mode, self.args.hri_station_name)
        self.get_logger().info("WorkCellPublisher Ready...")

        timer_period = 0.1
        self.timer = self.create_timer(timer_period, self.timer_callback)


    def argument_parsing(self, args):
        parser = argparse.ArgumentParser(
            description='Dummy Example for Arguments use')

        parser.add_argument('-hri_station_name',
                            type=str,
                            metavar='station_X',
                            default="STATION_X",
                            help="Name of the station GUI")
    
        parser.add_argument('-mode',
                            type=str,
                            metavar='dispenser_ingestor',
                            default="DISPENSER_INGESTOR",
                            help="IS a DISPENSER, INGESTOR or BOTH")
    

        self.args = parser.parse_args(args[1:])

    def timer_callback(self):
        action = self.update_GUI()
        if action == "close_window":
            self.destroy_node()
            rclpy.shutdown()


    def publish_message(self, message):
        msg = String()
        msg.data = message
        self.publisher_.publish(msg)


    def update_GUI(self):
        return self.hri_obj.update()


def main(args=None):
    rclpy.init(args=args)
    args_without_ros = rclpy.utilities.remove_ros_args(args)

    wcp_publisher = WorkCellPublisher(args_without_ros)
    rclpy.spin(wcp_publisher)
    wcp_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()