# ROS2 Assignment 2 — Report

## Task 1: Services, Parameters and Launch Files

### Overview
This project contains two ROS 2 packages:
- rover_interfaces: Contains the custom SetMode service definition (`string mode` request; `bool success`, `string message` response).
- rover_basics: Contains- 
  - `battery_node`: Publishes battery percentage on `/battery` (`std_msgs/Float32`) at 2 Hz and drains at the dynamic `drain_rate` parameter every 10 s.
  - `mode_server`: Provides the `/set_mode` service (`rover_interfaces/srv/SetMode`) and publishes the current mode on `/mode` (`std_msgs/String`).
  - `bringup.launch.py`: launches both `battery_node` and `mode_server` nodes together.

### rqt_graph
![Task 1 rqt_graph](media/rqt_graph.png)
