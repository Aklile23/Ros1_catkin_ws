# Service Activity - Custom Services Solution

This folder contains solution code for a service activity that demonstrates how to use custom ROS services. The activity implements a battery monitoring system that controls LED panels through service calls.

## Files Description

### `led_panel.py`
**Purpose:** ROS Service Server that controls LED panel states.

**What it does:**
- Initializes a ROS node named `led_panel`
- Creates a service server `/set_led` that accepts `BatteryController` service requests
- Maintains an array of 3 LED states: `[0, 0, 0]` (all LEDs off initially)
- When a service request is received:
  - Validates the LED number (must be 1-3)
  - Validates the state (must be 0 or 1)
  - Updates the LED state in the array
  - Returns `True` if successful, `False` if validation fails
- Continuously logs the current LED states at 10 Hz

**Key ROS Concepts:**
- **Service Server:** Provides the `/set_led` service
- **Custom Service:** Uses `my_robot_msgs.srv.BatteryController`
- **Service Request:** Receives `led_num` (int8) and `state` (uint8)
- **Service Response:** Returns `success` (bool)
- **State Management:** Maintains LED states in a global array
- **Input Validation:** Validates LED number and state before updating

**Service Definition:**
- **Request:**
  - `int8 led_num` - LED number (1, 2, or 3)
  - `uint8 state` - LED state (0 = off, 1 = on)
- **Response:**
  - `bool success` - Whether the operation was successful

**Usage:**
```bash
rosrun my_robot_tutorials led_panel.py
```

---

### `battery.py`
**Purpose:** ROS Service Client that simulates battery states and controls LEDs accordingly.

**What it does:**
- Initializes a ROS node named `battery`
- Simulates battery state changes:
  - Starts with battery "full"
  - After 7 seconds: battery becomes "empty"
  - After 3 more seconds: battery becomes "full"
  - Repeats this cycle
- When battery state changes:
  - Calls the `/set_led` service to update LED panel
  - Maps battery states to LED states:
    - "empty" → LED state = 1 (on)
    - "full" → LED state = 0 (off)
- Uses LED number 1 for the battery indicator

**Key ROS Concepts:**
- **Service Client:** Calls the `/set_led` service
- **Service Proxy:** Creates a proxy to call the service
- **Service Availability:** Waits for service to be available before calling
- **Error Handling:** Catches and logs service exceptions
- **State Simulation:** Simulates real-world battery behavior with timing

**How it works:**
1. Waits for the `/set_led` service to become available
2. Creates a service proxy
3. Simulates battery cycles:
   - Battery full (LED off) for 7 seconds
   - Battery empty (LED on) for 3 seconds
   - Repeats

**Usage:**
```bash
rosrun my_robot_tutorials battery.py
```

---

## Custom Service Definition

The custom service is defined in: `my_robot_msgs/srv/BatteryController.srv`

**Service Structure:**
```srv
int8 led_num      # Request: LED number (1-3)
uint8 state       # Request: LED state (0=off, 1=on)
---
bool success      # Response: Operation success status
```

**Service Parts:**
- **Above `---`:** Request fields (what the client sends)
- **Below `---`:** Response fields (what the server returns)

---

## System Architecture

```
battery.py                    led_panel.py
      |                              |
      | simulates battery            | creates service
      | state changes                | /set_led
      |                              |
      | waits for service            | maintains LED states
      |                              | [0, 0, 0]
      |                              |
      | calls service                |
      | BatteryController(1, 1) ---->|
      |                              | callback_set_led()
      |                              | validates input
      |                              | updates LED[0] = 1
      |                              |
      | <----------------------------|
      | receives response (success)   |
      |                              |
      | logs LED state               |
```

## Testing the System

1. **Terminal 1 - Start the LED panel server:**
   ```bash
   rosrun my_robot_tutorials led_panel.py
   ```
   You should see continuous output showing LED states:
   ```
   [0, 0, 0]
   [0, 0, 0]
   ...
   ```

2. **Terminal 2 - Start the battery simulator:**
   ```bash
   rosrun my_robot_tutorials battery.py
   ```
   You should see:
   ```
   Battery is empty
   LED set to True
   Battery is full
   LED set to True
   ...
   ```

3. **Terminal 3 - Monitor the LED states:**
   Watch Terminal 1 - you should see the LED states change:
   ```
   [0, 0, 0]  # Battery full
   [0, 0, 0]
   ...
   [1, 0, 0]  # Battery empty (LED 1 turns on)
   [1, 0, 0]
   ...
   [0, 0, 0]  # Battery full again (LED 1 turns off)
   ```

4. **Manual service call (optional):**
   ```bash
   # Turn on LED 2
   rosservice call /set_led "led_num: 2
   state: 1"
   
   # Turn off LED 3
   rosservice call /set_led "led_num: 3
   state: 0"
   ```

5. **Check service information:**
   ```bash
   # List services
   rosservice list
   
   # Get service type
   rosservice type /set_led
   # Output: my_robot_msgs/BatteryController
   
   # Get service definition
   rosservice info /set_led
   ```

---

## Code Flow Explanation

### Battery Simulation Cycle:
1. **Initial State:** Battery is "full", LED 1 is off (state = 0)
2. **After 7 seconds:** Battery becomes "empty"
   - Calls service: `BatteryController(led_num=1, state=1)`
   - LED 1 turns on
3. **After 3 seconds:** Battery becomes "full"
   - Calls service: `BatteryController(led_num=1, state=0)`
   - LED 1 turns off
4. **Cycle repeats**

### LED Panel Validation:
- **LED Number Validation:** Must be between 1 and 3 (inclusive)
- **State Validation:** Must be 0 or 1
- **Array Indexing:** LED numbers (1-3) map to array indices (0-2)

---

## Modifying the Code

### Change Battery Timing:
```python
rospy.sleep(10)  # Wait 10 seconds instead of 7
```

### Control Different LEDs:
```python
# Control LED 2 instead of LED 1
response = service(2, state)
```

### Add More LEDs:
```python
# In led_panel.py, change the array size
led_states = [0, 0, 0, 0, 0]  # 5 LEDs instead of 3
# Update validation: if(led_number > 5) or (led_number <=0)
```

### Change LED Panel Update Rate:
```python
rate = rospy.Rate(5)  # Update at 5 Hz instead of 10 Hz
```

---

## Learning Points

- **Custom Services:** How to define and use custom service types
- **Service Server:** Creating a service server with validation logic
- **Service Client:** Calling services from a client node
- **State Management:** Maintaining state in a service server
- **Input Validation:** Validating service request parameters
- **Error Handling:** Handling service call failures
- **Service Communication:** Request-response pattern with custom data types
- **Real-world Simulation:** Simulating hardware behavior (battery states)
- **Timing Control:** Using `rospy.sleep()` for timing-based behavior

## Custom Services vs Standard Services

| **Standard Services** | **Custom Services** |
|----------------------|---------------------|
| `rospy_tutorials.srv.AddTwoInts` | `my_robot_msgs.srv.BatteryController` |
| Generic purpose | Application-specific |
| Limited to tutorial examples | Designed for your robot |
| No need to build | Must build service package |
| Simple data types | Complex, meaningful structures |

## Building Custom Services

Before using custom services, you must build the service package:

```bash
cd ~/catkin_ws
catkin_make
source devel/setup.bash
```

This compiles the `.srv` files and generates Python/C++ code that can be imported.

## Troubleshooting

**Service not found:**
- Make sure `led_panel.py` is running before `battery.py`
- Check that the service package is built: `catkin_make`

**LED state not updating:**
- Verify the service call is successful (check response)
- Check that LED number is valid (1-3)
- Ensure state is 0 or 1

**Import errors:**
- Rebuild the workspace: `catkin_make`
- Source the setup file: `source devel/setup.bash`

