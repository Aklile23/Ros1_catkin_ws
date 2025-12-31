#!/usr/bin/env python3

import rospy
from std_srvs.srv import SetBool

if __name__ == "__main__": 
    rospy.init_node('reset_number_count_client')
    rospy.wait_for_service('/reset_number_count')

    try:
        reset_number_count = rospy.ServiceProxy('/reset_number_count', SetBool) 
        response = reset_number_count(True)
        rospy.loginfo(str(response.message))
    except rospy.ServiceException as e:
        rospy.logerr("Service call failed: " + str(response.message))