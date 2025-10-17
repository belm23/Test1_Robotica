import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/belen/Documents/Robotica/test1/install/visual_pubsub'
