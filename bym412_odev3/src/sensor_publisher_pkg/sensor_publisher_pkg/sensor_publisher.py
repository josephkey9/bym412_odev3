import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class SensorPublisher(Node):
    def __init__(self):
        super().__init__('sensor_publisher')
        # 0.1 saniyede bir yayın yap (10 Hz)
        self.publisher_ = self.create_publisher(Float32, 'sensor_value', 10)
        timer_period = 0.1  
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.get_logger().info('Sensor Publisher Node started.')

    def timer_callback(self):
        # Rastgele sayı üretimi (0, 20) aralığında
        sensor_data = random.uniform(0.0, 20.0)
        msg = Float32()
        msg.data = sensor_data
        self.publisher_.publish(msg)  
        self.get_logger().info(f'Publishing sensor value: {msg.data:.2f}')

def main(args=None):
    rclpy.init(args=args)
    sensor_publisher = SensorPublisher()
    rclpy.spin(sensor_publisher)
    sensor_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
