#! /usr/bin/env python3

import rospy
from my_robot_msgs.srv import BatteryController

def set_led(battery_state):
    rospy.wait_for_service("/set_led")
    try:
        service = rospy.ServiceProxy("/set_led", BatteryController)
        state = 0
        if battery_state == "empty":
            state = 1
        response = service(1, state)
        rospy.loginfo("LED set to " + str(response))
    except rospy.ServiceException as e:
        rospy.logerr(e)
        return False

if __name__ == "__main__":
    rospy.init_node("battery")
    
    battery_state = "full"

    while not rospy.is_shutdown():
        rospy.sleep(7)
        battery_state = "empty"
        rospy.loginfo("Battery is empty")
        set_led(battery_state)
        rospy.sleep(3)
        battery_state = "full"
        rospy.loginfo("Battery is full")
        set_led(battery_state)
