from rover_interfaces.srv import SetMode

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class ModeServer(Node):

    def __init__(self):
        super().__init__('mode_server')
        self.srv_ = self.create_service(SetMode, '/set_mode', self.set_mode_callback)
        self.publisher_ = self.create_publisher(String, '/mode', 10)
        self.mode = ''
        
    def set_mode_callback(self, request, response):
    	self.mode = request.mode
    	response.message = request.mode
    	response.success = True
    	msg = String()
    	msg.data = self.mode
    	self.publisher_.publish(msg)
    	self.get_logger().info('Incoming request\nmode: %s' % (request.mode))
    	return response
    	
def main(args=None):
	rclpy.init(args=args)
	mode_server = ModeServer()
	rclpy.spin(mode_server)	
	rclpy.shutdown()
	
if __name__ == '__main__':
    main()
