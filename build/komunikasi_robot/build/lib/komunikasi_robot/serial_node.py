import rclpy
import serial
from rclpy.node import Node
from std_msgs.msg import Float32, Float32MultiArray, String


class SerialNode(Node):
    def __init__(self):
        super().__init__('serial_node')
        self.ser = None
        self.roda = None  # None = belum ada perintah roda, jadi belum ada yang dikirim
        self.grip = 0.0

        self.create_subscription(Float32MultiArray, '/wheel_speeds', self.on_roda, 10)
        self.create_subscription(Float32, '/grip/command', self.on_grip, 10)
        self.status_pub = self.create_publisher(String, '/status_stm32', 10)

        self.create_timer(0.1, self.baca_status)
        self.create_timer(2.0, self.sambung)  # coba sambung ulang tiap 2 detik
        self.sambung()  # node tetap jalan walau STM32 belum dicolok
        self.get_logger().info("Serial node aktif")

    def sambung(self):
        if self.ser is not None:
            return
        try:
            self.ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.1)
            self.get_logger().info("Serial terkoneksi ke STM32")
        except OSError as exc:  # SerialException turunan OSError
            self.get_logger().warning(f"Serial belum tersedia: {exc}")

    def on_roda(self, msg):
        self.roda = msg.data
        self.kirim()

    def on_grip(self, msg):
        self.grip = msg.data
        self.kirim()

    def kirim(self):
        if self.ser is None or self.roda is None:
            return
        perintah = ','.join(f'{v:.2f}' for v in (*self.roda, self.grip))
        try:
            self.ser.write(f'{perintah}\n'.encode())
            self.get_logger().debug(f"Kirim ke STM32: {perintah}")
        except OSError as exc:
            self.get_logger().warning(f"Gagal mengirim ke STM32: {exc}")
            self.ser = None

    def baca_status(self):
        if self.ser is None:
            return
        try:
            if self.ser.in_waiting:
                data = self.ser.readline().decode(errors='ignore').strip()
                if data:
                    self.status_pub.publish(String(data=data))
        except OSError as exc:
            self.get_logger().warning(f"Gagal membaca dari STM32: {exc}")
            self.ser = None


def main(args=None):
    rclpy.init(args=args)
    node = SerialNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()