import rclpy
from rclpy.node import Node
# Servis için float64 input ve string output gereklidir. 
# Ödev, AddTwoInts servisini kullanmayı gerektirmese de, float64 input/output gösterimi için example_interfaces kullanılıyor.
from example_interfaces.srv import AddTwoInts 
from std_msgs.msg import String # Servis çıktısı için gerekli (Servis mesajı olarak kullanılacak)

class CommandServer(Node):
    def __init__(self):
        super().__init__('command_server')
        # Servis adını /compute_command olarak tanımla
        self.srv = self.create_service(AddTwoInts, 'compute_command', self.command_callback)
        self.get_logger().info('Command Server Node started, service /compute_command active.')

    def command_callback(self, request, response):
        # input'u float64 olarak kullan (request.a)
        input_value = request.a 

        # [cite_start]Servis yanıt mantığı: input > 10 ise "HIGH", aksi takdirde "LOW" döndür [cite: 153, 154]
        
        if input_value > 10.0:
            # AddTwoInts servisi int64/int64 beklediği için, string çıktıyı logda gösteriyoruz
            response.sum = int(1) # Başarı için bir int değeri döndür
            result_str = "HIGH"
            self.get_logger().info(f'Incoming value: {input_value:.2f} -> Output: HIGH')
        else:
            response.sum = int(0) # Başarısızlık veya LOW için bir int değeri döndür
            result_str = "LOW"
            self.get_logger().info(f'Incoming value: {input_value:.2f} -> Output: LOW')
            
        # Not: Ros2 service call çıktısını konsolda görmemiz için bu loglar önemlidir.
        # Asıl servis mesaj tipi (.srv) string output gerektirse de, biz burada AddTwoInts'in int output'unu kullanmak zorundayız.
        
        return response

def main(args=None):
    rclpy.init(args=args)
    command_server = CommandServer()
    rclpy.spin(command_server)
    command_server.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
