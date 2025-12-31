# Auto Navigation Scripts - Robot Navigation

This folder contains scripts for robot navigation using the ROS Navigation Stack. These scripts handle initial pose setting and goal navigation for autonomous robots.

## Scripts Overview

### `init_pose.py`
**Purpose:** Sets the initial pose of the robot for localization (AMCL).

**What it does:**
- Initializes a ROS node named `init_pose`
- Subscribes to `/odom` topic to get the robot's current pose from Gazebo/simulator
- Publishes the pose to `/initialpose` topic (used by AMCL for localization)
- Copies position (x, y) and orientation (quaternion) from odometry to initial pose message
- Essential for proper robot localization in the map

**Key ROS Concepts:**
- **Initial Pose:** The starting position and orientation of the robot in the map
- **Odometry:** `/odom` topic provides robot's position from wheel encoders/simulator
- **AMCL:** Adaptive Monte Carlo Localization uses `/initialpose` to initialize particle filter
- **Pose Message:** `PoseWithCovarianceStamped` - position and orientation with uncertainty
- **Frame ID:** `"map"` - the coordinate frame for the map

**Message Flow:**
```
Gazebo/Simulator
      |
      | publishes Odometry
      v
   /odom topic
      |
      | init_pose.py subscribes
      | copies pose data
      | publishes to /initialpose
      v
/initialpose topic
      |
      | AMCL subscribes
      v
Localization System
```

**Usage:**
```bash
# Make sure robot is running in Gazebo/simulator first
rosrun auto_nav init_pose.py
```

**When to use:**
- At the start of navigation
- After robot localization is lost
- When robot position needs to be reset in the map
- Before sending navigation goals

---

### `goal_pose.py`
**Purpose:** Sends navigation goals to move_base for autonomous navigation.

**What it does:**
- Initializes a ROS node named `goal_pose`
- Creates an action client for `move_base` action server
- Waits for the move_base action server to be available
- Creates a navigation goal with:
  - Position: x = -2.16, y = 0.764, z = 0
  - Orientation: quaternion (z = 0.662, w = 0.750)
- Sends the goal to move_base
- Monitors goal progress through callbacks
- Waits for goal completion

**Key ROS Concepts:**
- **Action Client:** `actionlib.SimpleActionClient` - communicates with action servers
- **Move Base:** ROS navigation stack's action server for path planning and execution
- **Navigation Goal:** Target position and orientation for the robot
- **Action Callbacks:**
  - `active_cb`: Called when goal becomes active
  - `feedback_cb`: Called periodically with progress updates
  - `done_cb`: Called when goal completes (success/failure)
- **Goal Status:**
  - Status 3: Goal reached (SUCCEEDED)
  - Status 2: Goal cancelled (PREEMPTED)
  - Status 4: Goal aborted (ABORTED)
  - Status 8: Goal cancelled (LOST)

**Goal Structure:**
```python
goal.target_pose.header.frame_id = "map"  # Coordinate frame
goal.target_pose.pose.position.x = -2.16  # X coordinate (meters)
goal.target_pose.pose.position.y = 0.764  # Y coordinate (meters)
goal.target_pose.pose.orientation.z = 0.662  # Quaternion z
goal.target_pose.pose.orientation.w = 0.750   # Quaternion w
```

**Usage:**
```bash
# Make sure move_base is running first
rosrun auto_nav goal_pose.py
```

**Prerequisites:**
- Robot must be localized (AMCL running)
- Move_base action server must be running
- Map must be loaded
- Costmaps must be configured

---

## System Architecture

```
Gazebo/Simulator
      |
      | publishes Odometry
      v
   /odom topic
      |
      | init_pose.py reads
      | publishes to /initialpose
      v
/initialpose topic
      |
      | AMCL uses for localization
      v
Localization (AMCL)
      |
      | provides pose estimate
      v
move_base action server
      |
      | goal_pose.py sends goals
      | receives feedback
      v
Path Planning & Execution
      |
      | publishes cmd_vel
      v
Robot Movement
```

## Complete Navigation Workflow

### Step 1: Start Robot in Simulation
```bash
# Launch Gazebo with robot
roslaunch turtlebot3_gazebo turtlebot3_world.launch
```

### Step 2: Start Navigation Stack
```bash
# Launch navigation (move_base, AMCL, etc.)
roslaunch turtlebot3_navigation turtlebot3_navigation.launch
```

### Step 3: Set Initial Pose
```bash
# Set robot's initial position in the map
rosrun auto_nav init_pose.py
```

### Step 4: Send Navigation Goal
```bash
# Send robot to target location
rosrun auto_nav goal_pose.py
```

---

## Understanding Navigation Components

### 1. **Initial Pose (`init_pose.py`)**
- **Purpose:** Tell AMCL where the robot is in the map
- **Input:** Current pose from `/odom` (simulator/odometry)
- **Output:** Pose published to `/initialpose`
- **Why needed:** AMCL needs a starting point for localization

### 2. **Navigation Goal (`goal_pose.py`)**
- **Purpose:** Command robot to navigate to a specific location
- **Input:** Target position and orientation
- **Output:** Goal sent to `move_base` action server
- **Result:** Robot plans path and moves to goal

---

## Modifying the Code

### Change Initial Pose Manually:
```python
# In init_pose.py, instead of reading from /odom:
init_msg.pose.pose.position.x = 0.0
init_msg.pose.pose.position.y = 0.0
init_msg.pose.pose.orientation.w = 1.0  # Facing forward
```

### Change Navigation Goal:
```python
# In goal_pose.py, modify goal coordinates:
goal.target_pose.pose.position.x = 1.0   # New X position
goal.target_pose.pose.position.y = 2.0   # New Y position

# Change orientation (facing different direction):
goal.target_pose.pose.orientation.z = 0.0
goal.target_pose.pose.orientation.w = 1.0  # Facing forward
```

### Add Multiple Goals:
```python
# Create list of goals
goals = [
    {"x": 1.0, "y": 0.0, "z": 0.0, "w": 1.0},
    {"x": 2.0, "y": 1.0, "z": 0.707, "w": 0.707},
    {"x": 0.0, "y": 0.0, "z": 0.0, "w": 1.0}  # Return home
]

for goal_data in goals:
    goal = MoveBaseGoal()
    goal.target_pose.header.frame_id = "map"
    goal.target_pose.pose.position.x = goal_data["x"]
    goal.target_pose.pose.position.y = goal_data["y"]
    goal.target_pose.pose.orientation.z = goal_data["z"]
    goal.target_pose.pose.orientation.w = goal_data["w"]
    
    navclient.send_goal(goal, done_cb, active_cb, feedback_cb)
    navclient.wait_for_result()
```

---

## Understanding Quaternions

Quaternions represent 3D orientation. For 2D navigation (ground robots):
- **z** and **w** components are most important
- **x** and **y** are typically 0 for flat ground

**Common orientations:**
```python
# Facing forward (0 degrees)
z = 0.0, w = 1.0

# Facing right (90 degrees)
z = 0.707, w = 0.707

# Facing backward (180 degrees)
z = 1.0, w = 0.0

# Facing left (-90 degrees)
z = -0.707, w = 0.707
```

**Convert angle to quaternion:**
```python
import math
angle = math.radians(45)  # 45 degrees in radians
z = math.sin(angle / 2)
w = math.cos(angle / 2)
```

---

## Testing and Verification

### Check Initial Pose:
```bash
# See if initial pose was set
rostopic echo /initialpose

# Check AMCL pose estimate
rostopic echo /amcl_pose
```

### Monitor Navigation:
```bash
# See move_base status
rostopic echo /move_base/status

# See current goal
rostopic echo /move_base/current_goal

# Monitor feedback
rostopic echo /move_base/feedback
```

### Check Robot Position:
```bash
# See odometry
rostopic echo /odom

# See AMCL localization
rostopic echo /amcl_pose

# See transform tree
rosrun tf view_frames
```

---

## Troubleshooting

**Initial pose not working:**
- Make sure `/odom` topic is publishing: `rostopic echo /odom`
- Check AMCL is running: `rosnode list | grep amcl`
- Verify `/initialpose` topic exists: `rostopic list | grep initialpose`

**Goal not being sent:**
- Check move_base is running: `rosnode list | grep move_base`
- Verify action server is available: `rostopic list | grep move_base`
- Wait for move_base to fully initialize (may take a few seconds)

**Robot not moving:**
- Check if goal was accepted: Look for "Goal pose is being processed"
- Verify robot is localized: Check `/amcl_pose` topic
- Check for obstacles in costmap
- Ensure `/cmd_vel` is being published: `rostopic echo /cmd_vel`

**Goal fails immediately:**
- Robot might not be localized properly
- Goal might be in an unreachable area (obstacle/outside map)
- Check move_base logs for error messages

**Status codes:**
- **Status 3 (SUCCEEDED):** Goal reached successfully
- **Status 2 (PREEMPTED):** Goal was cancelled
- **Status 4 (ABORTED):** Goal failed (obstacle, timeout, etc.)
- **Status 8 (LOST):** Connection lost with action server

---

## Learning Points

- **Initial Pose:** Setting robot's starting position for localization
- **Navigation Goals:** Sending target positions to navigation stack
- **Action Clients:** Using actionlib for long-running navigation tasks
- **Move Base:** ROS navigation stack's path planning system
- **AMCL:** Adaptive Monte Carlo Localization for robot localization
- **Odometry:** Robot's position estimate from wheel encoders
- **Quaternions:** Representing 3D orientation
- **Frame IDs:** Coordinate frames in ROS (map, odom, base_link)

## Prerequisites

Before using these scripts, ensure:
- ROS Navigation Stack is installed
- Move_base is configured and running
- AMCL is running for localization
- Map is loaded
- Robot is in simulation or has odometry

## Related ROS Packages

- **move_base:** Navigation action server
- **amcl:** Adaptive Monte Carlo Localization
- **costmap_2d:** Obstacle avoidance
- **global_planner:** Path planning
- **base_local_planner:** Local trajectory planning

These scripts provide the foundation for autonomous robot navigation!

