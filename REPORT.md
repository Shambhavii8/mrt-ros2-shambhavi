# ROS2 Assignment 2 — Report

## Task 1: Services, Parameters, and Launch Files

### Overview
- Created the `rover_interfaces` (`ament_cmake`) package with the custom service `SetMode.srv` (`string mode` request; `bool success`, `string message` response).
- Created the `rover_basics` (`ament_python`) package containing:
  - `battery_node`: publishes simulated battery percentage on `/battery` (`std_msgs/Float32`) at 2 Hz and drains at the dynamic `drain_rate` parameter every 10 s.
  - `mode_server`: exposes the `/set_mode` service (`rover_interfaces/srv/SetMode`) and publishes the active mode on `/mode` (`std_msgs/String`).
  - `bringup.launch.py`: launches both `battery_node` and `mode_server` together.

### rqt_graph
![Task 1 rqt_graph](media/rqt_graph.png)
