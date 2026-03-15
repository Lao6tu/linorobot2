import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/ros/linorobot2_ws/src/linorobot2/obstacle_notification/install/obstacle_notification'
