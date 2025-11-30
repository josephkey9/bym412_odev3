from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'sensor_publisher_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # KRİTİK EKLENTİ: Launch dosyasının yolunu buraya ekleyin
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*launch.py'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='yusufozpamuk',
    maintainer_email='yusuf123.ozpamuk@outlook.com',
    description='ROS 2 Sensor Publisher for BYM412 Odev 3',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'sensor_publisher = sensor_publisher_pkg.sensor_publisher:main',
        ],
    },
)
