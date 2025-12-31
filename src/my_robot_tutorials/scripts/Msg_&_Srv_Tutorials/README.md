# Message & Service Tutorials - Custom Messages

This folder contains code examples for learning how to use custom ROS messages. Custom messages allow you to define your own data structures for communication between ROS nodes.

## Files Description

### `hw_status_publisher.py`
**Purpose:** ROS Publisher Node that publishes hardware status information using a custom message type.

**What it does:**
- Initializes a ROS node named `hardware_status_publisher`
- Creates a publisher that publishes `HardwareStatus` messages to the `/my_robot/hardware_status` topic
- Publishes hardware status information at a rate of 5 Hz (5 times per second)
- The message contains:
  - **Temperature:** Set to 45 (degrees)
  - **Motor Status:** Set to `True` (motors are running)
  - **Debug Message:** "Everything is running smoothly"

**Key ROS Concepts:**
- **Custom Messages:** Using user-defined message types instead of standard ROS messages
- **Message Import:** `from my_robot_msgs.msg import HardwareStatus` - importing custom message
- **Topic:** `/my_robot/hardware_status` - the communication channel
- **Message Fields:** Accessing and setting message fields (temperature, are_motors_up, debug_message)
- **Publisher:** Publishing custom message types to topics

**Message Structure:**
The `HardwareStatus` message (defined in `my_robot_msgs/msg/HardwareStatus.msg`) contains:
```msg
int64 temperature        # Temperature reading
bool are_motors_up      # Motor status (true/false)
string debug_message    # Status description
```

**Usage:**
```bash
rosrun my_robot_tutorials hw_status_publisher.py
```

---

## Custom Message Definition

The custom message is defined in: `my_robot_msgs/msg/HardwareStatus.msg`

**Message Fields:**
- `int64 temperature` - Temperature value (64-bit integer)
- `bool are_motors_up` - Boolean flag indicating if motors are operational
- `string debug_message` - Text message describing the status

**Why Custom Messages?**
- Standard messages (`std_msgs`) may not fit your specific needs
- Custom messages allow you to bundle related data together
- Better organization and type safety
- More meaningful field names for your application

---

## System Architecture

```
hw_status_publisher.py
      |
      | publishes HardwareStatus
      v
/my_robot/hardware_status topic
      |
      | (any subscriber can receive)
      v
Subscriber Node(s)
```

---

## Testing the System

1. **Start the publisher:**
   ```bash
   rosrun my_robot_tutorials hw_status_publisher.py
   ```

2. **Monitor the topic:**
   ```bash
   rostopic echo /my_robot/hardware_status
   ```
   You should see output like:
   ```
   temperature: 45
   are_motors_up: True
   debug_message: "Everything is running smoothly"
   ---
   ```

3. **Check topic information:**
   ```bash
   # See topic type
   rostopic type /my_robot/hardware_status
   # Output: my_robot_msgs/HardwareStatus
   
   # See message definition
   rosmsg show my_robot_msgs/HardwareStatus
   # Output:
   # int64 temperature
   # bool are_motors_up
   # string debug_message
   
   # Get topic info
   rostopic info /my_robot/hardware_status
   ```

4. **Check publishing rate:**
   ```bash
   rostopic hz /my_robot/hardware_status
   # Should show ~5 Hz
   ```

---

## Modifying the Code

You can modify the hardware status values in the script:

```python
msg.temperature = 50        # Change temperature
msg.are_motors_up = False   # Change motor status
msg.debug_message = "Motors overheating!"  # Change message
```

You can also change the publishing rate:
```python
rate = rospy.Rate(10)  # Publish at 10 Hz instead of 5 Hz
```

---

## Creating a Subscriber (Example)

To receive these messages, you would create a subscriber like this:

```python
#!/usr/bin/env python3

import rospy
from my_robot_msgs.msg import HardwareStatus

def callback_hardware_status(msg):
    rospy.loginfo("Temperature: " + str(msg.temperature))
    rospy.loginfo("Motors Up: " + str(msg.are_motors_up))
    rospy.loginfo("Status: " + msg.debug_message)
    
    # Example: Check if temperature is too high
    if msg.temperature > 60:
        rospy.logwarn("WARNING: High temperature detected!")

if __name__ == '__main__':
    rospy.init_node("hardware_status_subscriber")
    
    sub = rospy.Subscriber('/my_robot/hardware_status', 
                          HardwareStatus, 
                          callback_hardware_status)
    
    rospy.loginfo("Subscriber started")
    rospy.spin()
```

---

## Learning Points

- **Custom Messages:** How to use user-defined message types
- **Message Import:** Importing custom messages from your own package
- **Message Fields:** Accessing and setting individual fields in a message
- **Message Structure:** Understanding how messages are defined in `.msg` files
- **Type Safety:** Custom messages provide better type checking than generic messages
- **Package Organization:** Messages are defined in a separate package (`my_robot_msgs`)

## Custom Messages vs Standard Messages

| **Standard Messages** | **Custom Messages** |
|----------------------|---------------------|
| `std_msgs/Int64` | `my_robot_msgs/HardwareStatus` |
| Single data type | Multiple related fields |
| Generic purpose | Application-specific |
| No need to build | Must build message package |
| Limited structure | Rich data structures |

## Building Custom Messages

Before using custom messages, you must build the message package:

```bash
cd ~/catkin_ws
catkin_make
source devel/setup.bash
```

This compiles the `.msg` files and generates Python/C++ code that can be imported.

