#! /usr/bin/env python3

import rospy
from std_msgs.msg import Int64

if __name__ == '__main__':
    rospy.init_node('number_publisher')
    pub = rospy.Publisher('/number', Int64, queue_size=10)
    rate = rospy.Rate(1)
    
    # publish_frequency = rospy.get_param('/publish_frequency')
    # we can set the value in the launch terminal using set_param then use it below
    # rate = rospy.Rate(publish_frequency)

    # or we can set the value in the code and use it like below

    # rospy.set_param('/publish_frequency', 10)
    # publish_frequency = rospy.get_param('/publish_frequency')
    # rate = rospy.Rate(publish_frequency)

    while not rospy.is_shutdown():
        msg = Int64()
        msg.data = 2
        pub.publish(msg)
        rate.sleep()

    rospy.loginfo("Node was stopped")