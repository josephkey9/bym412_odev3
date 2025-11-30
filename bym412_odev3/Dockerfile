# Temel imaj: ros:humble-ros-base
FROM ros:humble-ros-base

# Gerekli paketleri kur (pip ve example_interfaces)
RUN apt-get update && apt-get install -y \
    python3-pip \
    ros-humble-example-interfaces \
    && rm -rf /var/lib/apt/lists/*

# Çalışma dizini
WORKDIR /ws

# Kodları ve entrypoint.sh'yi kopyala
COPY src src/
COPY entrypoint.sh entrypoint.sh

# Bağımlılıkları kur ve kodu derle
RUN . /opt/ros/humble/setup.sh && \
    colcon build --symlink-install

# ENTRYPOINT betiği
ENTRYPOINT ["/bin/bash", "entrypoint.sh"]
