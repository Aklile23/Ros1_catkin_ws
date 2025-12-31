# ROS Catkin Workspace

This is a ROS (Robot Operating System) catkin workspace containing multiple packages for robot development, simulation, and tutorials.

## Packages

### `auto_nav`
Navigation package containing scripts for robot navigation:
- `goal_pose.py` - Goal pose publisher
- `init_pose.py` - Initial pose publisher

### `my_robot_bringup`
Launch configuration package for bringing up the robot system:
- `number_app.launch` - Launch file for the number application

### `my_robot_msgs`
Custom message and service definitions package:
- **Messages:**
  - `HardwareStatus.msg` - Hardware status message definition
- **Services:**
  - `BatteryController.srv` - Battery controller service
  - `ComputeDiskArea.srv` - Disk area computation service

### `my_robot_tutorials`
Tutorial package with example scripts covering ROS fundamentals:
- **Topic Tutorials:** Number publisher and counter examples
- **Service Tutorials:** Add two integers client/server examples
- **Message & Service Tutorials:** Hardware status publisher, battery and LED panel activities
- **Basic Nodes:** First node examples and smartphone interface

### `turtlebot3_simulations`
TurtleBot3 simulation packages for Gazebo:
- `turtlebot3_fake` - Fake TurtleBot3 node
- `turtlebot3_gazebo` - Gazebo simulation environments and configurations

## Building

To build this workspace:

```bash
cd catkin_ws
catkin_make
```

## Source Setup

After building, source the workspace:

```bash
source devel/setup.bash
```

