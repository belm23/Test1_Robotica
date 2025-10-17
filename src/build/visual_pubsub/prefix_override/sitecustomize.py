import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/belen/Documents/Robotica/ros2_tutorials/install/visual_pubsub'
