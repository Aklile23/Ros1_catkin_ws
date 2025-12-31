# Topic Activity - ROS Topics Tutorial

This folder contains code examples for learning ROS Topics. The assignment/question details are in `ros_topic_assignment.pdf`.

## Files Description

### `number_publisher.py`
**Purpose:** ROS Publisher Node that publishes numbers to a topic.

**What it does:**
- Initializes a ROS node named `number_publisher`
- Creates a publisher that publishes `Int64` messages to the `/number` topic
- Publishes the number `2` at a rate of 1 Hz (once per second)
- The publishing rate can be configured using ROS parameters (commented code shows examples)

**Key ROS Concepts:**
- **Publisher:** Sends data to a topic
- **Topic:** `/number` - the communication channel
- **Message Type:** `std_msgs/Int64` - 64-bit integer message
- **Rate Control:** Uses `rospy.Rate(1)` to control publishing frequency

**Usage:**
```bash
rosrun my_robot_tutorials number_publisher.py
```

---

### `number_counter.py`
**Purpose:** ROS Subscriber Node that receives numbers, accumulates them, and publishes the sum.

**What it does:**
- Initializes a ROS node named `number_counter`
- **Subscribes** to the `/number` topic to receive `Int64` messages
- Maintains a global counter that accumulates (adds) all received numbers
- **Publishes** the current counter value to the `/number_count` topic
- Provides a **service** `/reset_number_count` that allows resetting the counter to 0

**Key ROS Concepts:**
- **Subscriber:** Receives data from a topic
- **Callback Function:** `callback_receive_number()` - called whenever a message is received
- **Publisher:** Publishes the accumulated sum to `/number_count` topic
- **Service:** `/reset_number_count` - allows external nodes to reset the counter
- **Service Type:** `std_srvs/SetBool` - service that takes a boolean request

**How it works:**
1. When a number is received on `/number`, the callback function adds it to the counter
2. The updated counter value is immediately published to `/number_count`
3. The service can be called to reset the counter: `rosservice call /reset_number_count "data: true"`

**Usage:**
```bash
rosrun my_robot_tutorials number_counter.py
```

---

## System Architecture

```
number_publisher.py          number_counter.py
      |                            |
      | publishes Int64            | subscribes to /number
      v                            |
   /number topic <-----------------|
      |                            |
      |                            | publishes Int64
      |                            v
      |                      /number_count topic
      |                            |
      |                            |
      |                            | provides service
      |                            v
      |                    /reset_number_count service
```

## Testing the System

1. **Terminal 1 - Start the publisher:**
   ```bash
   rosrun my_robot_tutorials number_publisher.py
   ```

2. **Terminal 2 - Start the counter:**
   ```bash
   rosrun my_robot_tutorials number_counter.py
   ```

3. **Terminal 3 - Monitor the topics:**
   ```bash
   # See published numbers
   rostopic echo /number
   
   # See the counter value
   rostopic echo /number_count
   ```

4. **Reset the counter (optional):**
   ```bash
   rosservice call /reset_number_count "data: true"
   ```

## Learning Points

- **Publisher-Subscriber Pattern:** One node publishes data, another subscribes to it
- **Topic Communication:** Asynchronous, one-to-many communication
- **Message Types:** Using standard ROS message types (`std_msgs/Int64`)
- **Service Integration:** Combining topics with services for additional functionality
- **Rate Control:** Controlling the frequency of message publishing
- **Global Variables:** Using global variables to maintain state in callbacks

