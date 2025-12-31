# My Robot Tutorials - Basic ROS Examples

This package contains basic ROS tutorial scripts demonstrating fundamental concepts: nodes, publishers, and subscribers.

## Scripts Overview

### `my_first_node.py`
**Purpose:** Your first ROS node - demonstrates basic node initialization and logging.

**What it does:**
- Initializes a ROS node named `my_first_python_node`
- Logs a startup message
- Continuously prints "Hello" at a rate of 3 Hz (3 times per second)
- Demonstrates the basic structure of a ROS node

**Key ROS Concepts:**
- **Node Initialization:** `rospy.init_node()` - creates a ROS node
- **Logging:** `rospy.loginfo()` - prints messages to console
- **Rate Control:** `rospy.Rate(3)` - controls execution frequency
- **Node Lifecycle:** `rospy.is_shutdown()` - checks if node should stop
- **Main Loop:** Basic while loop structure for ROS nodes

**Usage:**
```bash
rosrun my_robot_tutorials my_first_node.py
```

**Output:**
```
This node has been started
Hello
Hello
Hello
...
```

---

### `robot_news_radio_transmitter.py`
**Purpose:** ROS Publisher Node that broadcasts robot news messages.

**What it does:**
- Initializes a ROS node named `robot_news_radio_transmitter`
- Creates a publisher that sends `String` messages to the `/robot_news` topic
- Publishes the message "Hello, this is Robot News Radio" at 2 Hz
- Uses `anonymous=True` to allow multiple instances of the node

**Key ROS Concepts:**
- **Publisher:** `rospy.Publisher()` - sends messages to a topic
- **Topic:** `/robot_news` - the communication channel
- **Message Type:** `std_msgs/String` - standard ROS string message
- **Anonymous Node:** `anonymous=True` - allows multiple nodes with same name
- **Message Creation:** Creating and populating message objects
- **Publishing:** `pub.publish(msg)` - sending messages to subscribers

**Usage:**
```bash
rosrun my_robot_tutorials robot_news_radio_transmitter.py
```

**What to monitor:**
```bash
# In another terminal, see the messages
rostopic echo /robot_news
```

---

### `smartphone.py`
**Purpose:** ROS Subscriber Node that receives and displays robot news.

**What it does:**
- Initializes a ROS node named `smartphone`
- Subscribes to the `/robot_news` topic to receive `String` messages
- When a message is received, the callback function logs it
- Uses `rospy.spin()` to keep the node running and listening

**Key ROS Concepts:**
- **Subscriber:** `rospy.Subscriber()` - receives messages from a topic
- **Callback Function:** `callback_receive_robot_news()` - called when message arrives
- **Topic Subscription:** Subscribing to the same topic as the publisher
- **Message Reception:** Receiving and processing incoming messages
- **Node Spinning:** `rospy.spin()` - keeps node alive to receive messages

**Usage:**
```bash
rosrun my_robot_tutorials smartphone.py
```

**Output:**
```
Receiving robot news:
data: "Hello, this is Robot News Radio"
Receiving robot news:
data: "Hello, this is Robot News Radio"
...
```

---

## System Architecture

```
robot_news_radio_transmitter.py          smartphone.py
      |                                        |
      | publishes String                      | subscribes to /robot_news
      v                                        |
   /robot_news topic <------------------------|
      |                                        |
      |                                        | callback_receive_robot_news()
      |                                        | logs the message
```

## Complete Example Workflow

### Step 1: Start the Publisher
```bash
# Terminal 1
rosrun my_robot_tutorials robot_news_radio_transmitter.py
```

### Step 2: Start the Subscriber
```bash
# Terminal 2
rosrun my_robot_tutorials smartphone.py
```

### Step 3: Observe Communication
You should see in Terminal 2:
```
Receiving robot news:
data: "Hello, this is Robot News Radio"
Receiving robot news:
data: "Hello, this is Robot News Radio"
...
```

### Step 4: Monitor Topics (Optional)
```bash
# Terminal 3 - See all topics
rostopic list

# Terminal 3 - See topic info
rostopic info /robot_news

# Terminal 3 - See messages directly
rostopic echo /robot_news

# Terminal 3 - Check publishing rate
rostopic hz /robot_news
```

---

## ROS Concepts Demonstrated

### 1. **Nodes**
- Basic units of computation in ROS
- Each script creates a node that can communicate with other nodes
- Nodes are identified by unique names

### 2. **Topics**
- Communication channels between nodes
- Publishers send messages, subscribers receive them
- Topics are identified by names (e.g., `/robot_news`)

### 3. **Messages**
- Data structures passed between nodes
- Standard types available (e.g., `std_msgs/String`)
- Messages have fields that can be set and read

### 4. **Publisher-Subscriber Pattern**
- Asynchronous communication
- One publisher can have multiple subscribers
- Decoupled: publisher doesn't know who's listening

### 5. **Callbacks**
- Functions called automatically when events occur
- In subscribers, callbacks process incoming messages
- Non-blocking: allows node to handle multiple tasks

---

## Learning Progression

1. **Start with `my_first_node.py`**
   - Understand basic node structure
   - Learn about logging and rate control
   - See how ROS nodes run continuously

2. **Move to `robot_news_radio_transmitter.py`**
   - Learn about publishers
   - Understand message creation
   - See how to send data to topics

3. **Complete with `smartphone.py`**
   - Learn about subscribers
   - Understand callback functions
   - See the full publisher-subscriber pattern

---

## Modifying the Code

### Change Publishing Rate:
```python
# In robot_news_radio_transmitter.py
rate = rospy.Rate(5)  # Publish at 5 Hz instead of 2 Hz
```

### Change Message Content:
```python
# In robot_news_radio_transmitter.py
msg.data = "Breaking news: Robot learns to code!"
```

### Change Topic Name:
```python
# In robot_news_radio_transmitter.py
pub = rospy.Publisher('/my_custom_topic', String, queue_size=10)

# In smartphone.py (must match!)
sub = rospy.Subscriber('/my_custom_topic', String, callback_receive_robot_news)
```

### Add More Logging:
```python
# In smartphone.py callback
def callback_receive_robot_news(msg):
    rospy.loginfo("Receiving robot news:")
    rospy.loginfo("Message content: " + msg.data)
    rospy.loginfo("Time received: " + str(rospy.get_time()))
```

---

## Troubleshooting

**Node not found:**
- Make sure the package is built: `catkin_make`
- Source the workspace: `source devel/setup.bash`
- Check script permissions: `chmod +x script_name.py`

**No messages received:**
- Ensure publisher is running before subscriber
- Check topic names match exactly
- Verify message types match

**Multiple nodes with same name:**
- Use `anonymous=True` in `rospy.init_node()` to allow duplicates
- Or use unique node names

**Messages not appearing:**
- Check if nodes are actually running: `rosnode list`
- Verify topic exists: `rostopic list`
- Check topic has publishers: `rostopic info /robot_news`

---

## Key Takeaways

- **Nodes** are the basic building blocks of ROS applications
- **Topics** enable communication between nodes
- **Publishers** send data, **Subscribers** receive data
- **Messages** are the data structures passed between nodes
- **Callbacks** handle incoming messages asynchronously
- The publisher-subscriber pattern is fundamental to ROS

These three scripts form the foundation for understanding ROS communication patterns!

