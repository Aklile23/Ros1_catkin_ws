#! /usr/bin/env python3

import rospy
from std_msgs.msg import String

def callback_receive_robot_news(msg):
    rospy.loginfo("Receiving robot news:")
    rospy.loginfo(msg)

if __name__ == '__main__':
    rospy.init_node('smartphone')
    sub = rospy.Subscriber('/robot_news', String, callback_receive_robot_news)
    rospy.spin()