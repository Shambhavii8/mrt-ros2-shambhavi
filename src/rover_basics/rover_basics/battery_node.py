import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class BatteryNode(Node):

    def __init__(self):
        super().__init__('battery_node')
        self.declare_parameter('drain_rate', 1.0)
        self.publisher_ = self.create_publisher(Float32, '/battery', 10)
        self.battery_percentage = 100.0
        publish_period = 0.5 # seconds
        drain_period = 10.0
      
        self.publish_timer = self.create_timer(publish_period, self.publish_battery)
        self.drain_timer = self.create_timer(drain_period, self.drain_battery)
        
    def publish_battery(self):
    	self.get_logger().info(f'{self.battery_percentage}%')
    	msg = Float32()
    	msg.data = self.battery_percentage
    	self.publisher_.publish(msg)
    	
    	
    def drain_battery(self):
    	drain_param = self.get_parameter('drain_rate').value
    	self.battery_percentage = max(0.0, self.battery_percentage - drain_param)
    	
def main(args=None):
	rclpy.init(args=args)
	battery_node = BatteryNode()
	rclpy.spin(battery_node)	
	battery_node.destroy_node()
	rclpy.shutdown()
	
if __name__ == '__main__':
    main()
