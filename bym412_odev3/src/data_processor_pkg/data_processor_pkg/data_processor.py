import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class DataProcessor(Node):
    def __init__(self):
        super().__init__('data_processor')
        # [cite_start]/sensor_value topic'ine abone ol [cite: 139]
        self.subscription = self.create_subscription(
            Float32,
            'sensor_value',
            self.listener_callback,
            10)
        # [cite_start]/processed_value topic'ine yayın yap [cite: 141, 142]
        self.publisher_ = self.create_publisher(Float32, 'processed_value', 10)
        self.get_logger().info('Data Processor Node started.')

    def listener_callback(self, msg):
        # [cite_start]Veri işleme: Gelen değeri 2 ile çarp [cite: 144]
        processed_data = msg.data * 2.0
        
        output_msg = Float32()
        output_msg.data = processed_data
        self.publisher_.publish(output_msg)
        self.get_logger().info(f'Received: {msg.data:.2f}, Processed: {output_msg.data:.2f}')

def main(args=None):
    rclpy.init(args=args)
    data_processor = DataProcessor()
    rclpy.spin(data_processor)
    data_processor.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
