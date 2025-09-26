#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
import yaml
import csv
import os
import sys
from datetime import datetime
import time
from ament_index_python.packages import get_package_share_directory

from autoware_auto_system_msgs.msg import AutowareState
from autoware_adapi_v1_msgs.msg import VehicleKinematics
from nav_msgs.msg import Odometry

class KinematicsRecorder(Node):
    def __init__(self, config_file: str):
        super().__init__('kinematics_recorder')

        # config.yaml の読み込み
        if not os.path.exists(config_file):
            self.get_logger().error(f"Config file not found: {config_file}")
            sys.exit(1)

        with open(config_file, 'r') as f:
            config = yaml.safe_load(f)

        self.output_dir = config['output_dir']
        os.makedirs(self.output_dir, exist_ok=True)

        self.kinematics_topic = config['kinematics_topic']
        self.accel_topic = config['accel_topic']

        # ファイル名: YYYYMMDDHHMM.csv
        timestamp_str = datetime.now().strftime('%Y%m%d%H%M')
        self.output_csv_path = os.path.join(self.output_dir, f"{timestamp_str}.csv")

        # CSVファイルの準備（ヘッダ行）
        self.csv_file = open(self.output_csv_path, 'w', newline='')
        self.csv_writer = csv.writer(self.csv_file)
        self.csv_writer.writerow(['timestamp', 'x', 'y', 'acceleration'])

        self.current_state = None
        self.latest_pose = None

        # Subscribers
        self.create_subscription(AutowareState, '/autoware/state', self.state_callback, 10)
        self.create_subscription(Odometry, self.kinematics_topic, self.kinematics_callback, 10)
        self.create_subscription(VehicleKinematics, self.accel_topic, self.accel_callback, 10)

    def state_callback(self, msg: AutowareState):
        self.current_state = msg.state

    def kinematics_callback(self, msg: Odometry):
        self.latest_pose = msg.pose.pose

    def accel_callback(self, msg: VehicleKinematics):
        if self.current_state != AutowareState.DRIVING:
            return
        if self.latest_pose is None:
            return

        timestamp = time.time()
        x = self.latest_pose.position.x
        y = self.latest_pose.position.y
        acceleration = msg.accel.accel.accel.linear.x

        self.csv_writer.writerow([timestamp, x, y, acceleration])

    def destroy_node(self):
        self.csv_file.close()
        super().destroy_node()

def main(args=None):
    rclpy.init(args=args)

    # 引数: config.yaml のパス
    if len(sys.argv) >= 2:
        config_file = sys.argv[1]
    else:
        # デフォルトでパッケージ内のconfig.yamlを利用
        pkg_share = get_package_share_directory('accelaration_recorder')
        config_file = os.path.join(pkg_share, 'config', 'config.yaml')

    node = KinematicsRecorder(config_file)

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()

