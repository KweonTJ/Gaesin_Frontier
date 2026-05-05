import serial
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class SerialBridgeNode(Node):
    def __init__(self):
        super().__init__('serial_bridge_node')

        self.declare_parameter('port', '/dev/ttyACM0')
        self.declare_parameter('baudrate', 115200)
        self.declare_parameter('read_period', 0.02)

        port = self.get_parameter('port').get_parameter_value().string_value
        baudrate = self.get_parameter('baudrate').get_parameter_value().integer_value
        read_period = self.get_parameter('read_period').get_parameter_value().double_value

        self.status_pub = self.create_publisher(String, '/conveyor/status', 10)
        self.cmd_sub = self.create_subscription(
            String,
            '/conveyor/cmd',
            self.cmd_callback,
            10
        )

        try:
            self.ser = serial.Serial(port, baudrate, timeout=0.01)
            self.get_logger().info(f'Serial opened: {port} @ {baudrate}')
        except Exception as e:
            self.get_logger().error(f'Failed to open serial port: {e}')
            raise

        self.timer = self.create_timer(read_period, self.read_serial_callback)

    def cmd_callback(self, msg: String):
        cmd = msg.data.strip()
        if not cmd:
            return

        line = cmd + '\n'
        try:
            self.ser.write(line.encode('utf-8'))
            self.get_logger().info(f'TX -> Arduino: {cmd}')
        except Exception as e:
            self.get_logger().error(f'Failed to write serial: {e}')

    def read_serial_callback(self):
        try:
            if self.ser.in_waiting > 0:
                line = self.ser.readline().decode('utf-8', errors='ignore').strip()
                if line:
                    out = String()
                    out.data = line
                    self.status_pub.publish(out)
                    self.get_logger().info(f'RX <- Arduino: {line}')
        except Exception as e:
            self.get_logger().error(f'Failed to read serial: {e}')

    def destroy_node(self):
        try:
            if hasattr(self, 'ser') and self.ser.is_open:
                self.ser.close()
        except Exception:
            pass
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = SerialBridgeNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()		
