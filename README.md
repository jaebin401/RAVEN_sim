# RAVEN_sim

<p align="center">
  <img src="images/RAVEN on RViz2.png" alt="RAVEN Rviz2" width="90%">
</p>

This ROS 2 workspace visualizes the RAVEN URDF in RViz. It is a visualization
and digital mirror, not a physics simulation or a motor controller.

## Build

```bash
source /opt/ros/$ROS_DISTRO/setup.bash
colcon build --symlink-install
source install/setup.bash
```

## Simulation-only visualization

This mode uses an open-loop demonstration publisher and does not require CAN
hardware.

```bash
ros2 launch raven_sim_demo demo.launch.py
```

## Manual slider visualization

```bash
ros2 launch raven_description display.launch.py \
  use_joint_state_gui:=true
```

## Hardware encoder visualization

Start RViz without the GUI publisher:

```bash
ros2 launch raven_description display.launch.py \
  use_joint_state_gui:=false
```

In another terminal, run `raven_joint_state_bridge` from `RAVEN_control`.
Start the desired RAVEN control application in a third terminal. The bridge
observes Type 17 position responses before motor enable and Type 2 operation
feedback after enable, so the control application does not depend on ROS 2.

Only one process may publish `/joint_states` at a time. Do not run the manual
GUI, simulation demo publisher, and hardware bridge together.
