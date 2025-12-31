#! /usr/bin/env python3

import rospy
from std_msgs.msg import String 

if __name__ == '__main__':
    rospy.init_node('robot_news_radio_transmitter' , anonymous=True)
    pub = rospy.Publisher('/robot_news', String, queue_size=10)
    rate = rospy.Rate(2)

    while not rospy.is_shutdown():
        msg = String()
        msg.data = "Hello, this is Robot News Radio"
        pub.publish(msg)
        rate.sleep()
    
    rospy.loginfo("Node was stopped")