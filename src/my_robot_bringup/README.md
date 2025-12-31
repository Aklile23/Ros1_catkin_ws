# My Robot Bringup - Launch Configuration Package

This package contains launch files for bringing up robot systems. Launch files allow you to start multiple ROS nodes and configure parameters with a single command.

## Package Overview

The `my_robot_bringup` package is a **bringup package** - a common ROS convention for packages that contain launch files to start up robot systems. Bringup packages typically:
- Launch multiple nodes together
- Set ROS parameters
- Configure the robot system
- Provide easy startup commands

## Launch Files

### `number_app.launch`
**Purpose:** Launch file to start the number publisher application with configuration.

**What it does:**
- Sets a ROS parameter `publish_frequency` with value `10` (Hz)
- Launches the `number_publisher` node from the `my_robot_tutorials` package
- Provides a single command to start the number publishing system

**Launch File Structure:**
```xml
<launch>
    <!-- Set ROS parameter -->
    <param name="publish_frequency" type="int" value="10" />
    
    <!-- Launch node -->
    <node name="number_publisher" 
          pkg="my_robot_tutorials" 
          type="number_publisher.py" />
</launch>
```

**Key ROS Concepts:**
- **Launch Files:** XML files that start multiple nodes and configure parameters
- **Parameters:** `<param>` tag sets ROS parameters available to all nodes
- **Nodes:** `<node>` tag launches ROS nodes with specified name, package, and type
- **Bringup Pattern:** Standard way to start robot systems

**Usage:**
```bash
roslaunch my_robot_bringup number_app.launch
```

---

## Understanding Launch Files

### Launch File Tags

#### `<launch>`
- Root element of every launch file
- Contains all other elements

#### `<param>`
- Sets ROS parameters (global variables)
- **Attributes:**
  - `name`: Parameter name
  - `type`: Data type (int, double, string, bool)
  - `value`: Parameter value

#### `<node>`
- Launches a ROS node
- **Attributes:**
  - `name`: Node name (can be different from script name)
  - `pkg`: Package name containing the node
  - `type`: Script/executable name
  - `output`: Where to send output (screen, log)

---

## How Launch Files Work

1. **Parameter Setting:**
   ```xml
   <param name="publish_frequency" type="int" value="10" />
   ```
   - Sets a parameter that nodes can access via `rospy.get_param('/publish_frequency')`
   - Available to all nodes launched in this file

2. **Node Launching:**
   ```xml
   <node name="number_publisher" 
         pkg="my_robot_tutorials" 
         type="number_publisher.py" />
   ```
   - Starts the `number_publisher.py` script
   - Node will be named `number_publisher` in the ROS graph
   - Script is located in `my_robot_tutorials` package

---

## Testing the Launch File

### Start the Application:
```bash
roslaunch my_robot_bringup number_app.launch
```

### Verify It's Running:

1. **Check if node is running:**
   ```bash
   rosnode list
   ```
   Should show: `number_publisher`

2. **Check the parameter:**
   ```bash
   rosparam get /publish_frequency
   ```
   Should output: `10`

3. **Monitor the topic:**
   ```bash
   rostopic echo /number
   ```
   Should see numbers being published

4. **Check publishing rate:**
   ```bash
   rostopic hz /number
   ```
   Should show approximately 10 Hz (if the node uses the parameter)

---

## Launch File vs Manual Node Start

### Without Launch File (Manual):
```bash
# Terminal 1: Set parameter
rosparam set /publish_frequency 10

# Terminal 2: Start node
rosrun my_robot_tutorials number_publisher.py
```

### With Launch File (Automated):
```bash
# Single command does everything
roslaunch my_robot_bringup number_app.launch
```

**Advantages of Launch Files:**
- Single command starts everything
- Consistent configuration
- Easy to share and document
- Can launch multiple nodes together
- Parameters are set automatically

---

## Extending the Launch File

### Add More Nodes:
```xml
<launch>
    <param name="publish_frequency" type="int" value="10" />
    
    <node name="number_publisher" 
          pkg="my_robot_tutorials" 
          type="number_publisher.py" />
    
    <!-- Add number counter node -->
    <node name="number_counter" 
          pkg="my_robot_tutorials" 
          type="number_counter.py" />
</launch>
```

### Add More Parameters:
```xml
<launch>
    <param name="publish_frequency" type="int" value="10" />
    <param name="number_value" type="int" value="5" />
    <param name="robot_name" type="string" value="my_robot" />
    
    <node name="number_publisher" 
          pkg="my_robot_tutorials" 
          type="number_publisher.py" />
</launch>
```

### Add Arguments (More Flexible):
```xml
<launch>
    <!-- Define argument with default value -->
    <arg name="frequency" default="10" />
    
    <!-- Use argument in parameter -->
    <param name="publish_frequency" type="int" value="$(arg frequency)" />
    
    <node name="number_publisher" 
          pkg="my_robot_tutorials" 
          type="number_publisher.py" />
</launch>
```

**Usage with argument:**
```bash
# Use default (10)
roslaunch my_robot_bringup number_app.launch

# Override with custom value
roslaunch my_robot_bringup number_app.launch frequency:=5
```

### Add Output Configuration:
```xml
<node name="number_publisher" 
      pkg="my_robot_tutorials" 
      type="number_publisher.py"
      output="screen" />
```
- `output="screen"`: Shows output in terminal
- `output="log"`: Saves to log file (default)

---

## Common Launch File Patterns

### 1. **Multiple Related Nodes:**
```xml
<launch>
    <node name="publisher" pkg="my_pkg" type="pub.py" />
    <node name="subscriber" pkg="my_pkg" type="sub.py" />
    <node name="processor" pkg="my_pkg" type="proc.py" />
</launch>
```

### 2. **Parameter Configuration:**
```xml
<launch>
    <param name="config_file" value="$(find my_pkg)/config/settings.yaml" />
    <rosparam file="$(find my_pkg)/config/params.yaml" />
</launch>
```

### 3. **Conditional Launching:**
```xml
<launch>
    <arg name="use_sim" default="false" />
    
    <node if="$(arg use_sim)" 
          name="simulator" 
          pkg="my_pkg" 
          type="sim.py" />
    
    <node unless="$(arg use_sim)" 
          name="real_robot" 
          pkg="my_pkg" 
          type="robot.py" />
</launch>
```

---

## Learning Points

- **Launch Files:** XML-based configuration for starting ROS systems
- **Parameters:** Global variables accessible by all nodes
- **Node Launching:** Starting nodes with specific names and configurations
- **Bringup Packages:** Standard pattern for robot startup configurations
- **Automation:** Single command to start complex systems
- **Configuration Management:** Centralized parameter and node management

## Best Practices

1. **Naming:** Use descriptive launch file names (e.g., `robot_bringup.launch`)
2. **Organization:** Group related nodes in the same launch file
3. **Parameters:** Set all configuration parameters in launch files
4. **Arguments:** Use arguments for values that might change
5. **Documentation:** Add comments explaining what each section does
6. **Testing:** Test launch files after creating or modifying them

## Troubleshooting

**Launch file not found:**
- Make sure package is built: `catkin_make`
- Source workspace: `source devel/setup.bash`
- Check file location: `launch/` directory in package

**Node not starting:**
- Verify package name is correct
- Check script name matches `type` attribute
- Ensure script has execute permissions: `chmod +x script.py`

**Parameter not set:**
- Check parameter name spelling
- Verify parameter is set before node uses it
- Use `rosparam list` to see all parameters

**Multiple instances:**
- Each `roslaunch` creates a new instance
- Use `rosnode kill` to stop specific nodes
- Press `Ctrl+C` in launch terminal to stop all nodes

---

## Related Topics

- **ROS Launch Files:** Official documentation on launch file syntax
- **ROS Parameters:** Understanding the parameter server
- **Bringup Packages:** ROS convention for startup packages
- **Node Management:** Starting and stopping ROS nodes

This bringup package provides a clean way to start and configure your robot systems!

