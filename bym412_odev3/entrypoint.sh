#!/bin/bash
set -e

# ROS 2 ve çalışma alanını kaynak göster
source /opt/ros/humble/setup.bash
source /ws/install/setup.bash

# Launch dosyasını arka planda çalıştır (KRİTİK: & ile çökme engellendi)
ros2 launch sensor_publisher_pkg my_project.launch.py & 

# Konteyneri açık tutmak için bekle (ZORUNLU)
wait
