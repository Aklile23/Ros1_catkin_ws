#! /usr/bin/env python3

import rospy
from std_msgs.msg import Int64
from std_srvs.srv import SetBool

counter = 0
pub = None

def handle_reset_counter(req):
    if req.data:
        global counter
        counter = 0
        return True, "Counter reset"
    return False, "Counter not reset"

def callback_receive_number(msg):
    global counter, pub
    counter += msg.data
    new_msg = Int64()
    new_msg.data = counter
    pub.publish(new_msg)

if __name__ == '__main__':
    rospy.init_node('number_counter')
    pub = rospy.Publisher('/number_count', Int64, queue_size=10)
    sub = rospy.Subscriber('/number', Int64, callback_receive_number)
    

    rospy.Service('/reset_number_count', SetBool, handle_reset_counter)
    
    rospy.spin()