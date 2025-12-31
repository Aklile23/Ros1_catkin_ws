# Service Tutorial - ROS Services

This folder contains code examples for learning ROS Services. Services provide synchronous request-response communication between ROS nodes.

## Files Description

### `add_two_ints_server.py`
**Purpose:** ROS Service Server that provides a service to add two integers.

**What it does:**
- Initializes a ROS node named `add_two_int_server`
- Creates a service server that listens on the `/add_two_ints` service
- When a request is received, it adds the two integers (`req.a + req.b`)
- Returns the sum as the response
- Logs the operation to the console
- Uses `rospy.spin()` to keep the node running and waiting for service calls

**Key ROS Concepts:**
- **Service Server:** Provides a service that can be called by clients
- **Service Type:** `rospy_tutorials.srv.AddTwoInts` - standard ROS tutorial service
- **Service Name:** `/add_two_ints` - the service endpoint
- **Request-Response:** Receives two integers (a, b) and returns their sum
- **Callback Function:** `handle_add_two_ints()` - processes incoming service requests

**Service Definition:**
- **Request:** Two integers (`a` and `b`)
- **Response:** One integer (`sum`)

**Usage:**
```bash
rosrun my_robot_tutorials add_two_ints_server.py
```

---

### `add_two_ints_client.py`
**Purpose:** ROS Service Client that calls the add_two_ints service.

**What it does:**
- Initializes a ROS node named `add_two_int_client`
- Waits for the `/add_two_ints` service to become available
- Creates a service proxy to call the service
- Calls the service with two integers: `5` and `2`
- Receives and displays the response (sum)
- Handles service exceptions if the call fails

**Key ROS Concepts:**
- **Service Client:** Calls a service and waits for a response
- **Service Proxy:** `rospy.ServiceProxy()` - creates a callable object for the service
- **Synchronous Communication:** The client waits for the server's response
- **Error Handling:** Uses try-except to handle service call failures
- **Service Availability:** `rospy.wait_for_service()` - blocks until service is available

**How it works:**
1. Waits for the service to be available (server must be running first)
2. Creates a proxy object that acts like a function
3. Calls the service with arguments: `add_two_ints(5, 2)`
4. Receives the response containing the sum
5. Logs the result: "Sum is: 7"

**Usage:**
```bash
rosrun my_robot_tutorials add_two_ints_client.py
```

---

## System Architecture

```
add_two_ints_client.py          add_two_ints_server.py
      |                                |
      | waits for service              | creates service
      |                                |
      | creates service proxy          | listens for requests
      |                                |
      | calls service                  |
      | (5, 2) ----------------------->|
      |                                | handle_add_two_ints()
      |                                | calculates: 5 + 2 = 7
      |                                |
      | <------------------------------|
      | receives response (sum = 7)    |
      |                                |
      | displays result                |
```

## Testing the System

1. **Terminal 1 - Start the service server:**
   ```bash
   rosrun my_robot_tutorials add_two_ints_server.py
   ```
   You should see:
   ```
   Add two ints server created
   Service server has been started
   ```

2. **Terminal 2 - Run the client:**
   ```bash
   rosrun my_robot_tutorials add_two_ints_client.py
   ```
   You should see:
   ```
   Sum of 5 and 2 is 7
   Sum is: 7
   ```

3. **Alternative - Call the service manually:**
   ```bash
   rosservice call /add_two_ints "a: 10
   b: 20"
   ```
   Response: `sum: 30`

4. **Check service information:**
   ```bash
   # List all services
   rosservice list
   
   # Get service type
   rosservice type /add_two_ints
   
   # Get service definition
   rosservice info /add_two_ints
   ```

## Differences: Topics vs Services

| **Topics** | **Services** |
|------------|--------------|
| Asynchronous (fire and forget) | Synchronous (request-response) |
| One-to-many communication | One-to-one communication |
| Continuous data stream | On-demand computation |
| Publisher doesn't wait | Client waits for response |
| Used for sensor data, commands | Used for calculations, queries |

## Learning Points

- **Service Server:** How to create and advertise a service
- **Service Client:** How to call a service and receive responses
- **Synchronous Communication:** Services block until response is received
- **Service Types:** Using predefined service types (`AddTwoInts`)
- **Error Handling:** Handling service call failures
- **Service Availability:** Waiting for services to become available before calling
- **Request-Response Pattern:** Understanding the service communication model

## Modifying the Client

You can modify the client to add different numbers by changing line 13:
```python
response = add_two_ints(10, 15)  # Change these values
```

