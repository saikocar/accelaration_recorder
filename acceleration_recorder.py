#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
import yaml
import csv
import os
from datetime import datetime
import time

from autoware_auto_system_msgs.msg import AutowareState
#指令値
#from autoware_auto_control_msgs.msg import AckermannControlCommand
#実測値
from autoware_adapi_v1_msgs.msg import VehicleKinematics
from nav_msgs.msg import Odometry  # 実際の型はこちら

class KinematicsRecorder(Node):
    def __init__(self):
        super().__init__('kinematics_recorder')

        # config.yamlの読み込み
        config_file = os.path.join(os.path.dirname(__file__), 'config.yaml')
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
        # 最新のposeを保持しておく
        self.latest_pose = msg.pose.pose

    def accel_callback(self, msg:VehicleKinematics ):
        if self.current_state != AutowareState.DRIVING:
            return
        if self.latest_pose is None:
            return

        timestamp = time.time()  # UNIX時間
        x = self.latest_pose.position.x
        y = self.latest_pose.position.y
        acceleration = msg.accel.accel.accel.linear.x

        self.csv_writer.writerow([timestamp, x, y, acceleration])

    def destroy_node(self):
        # ノード終了時にCSVを閉じる
        self.csv_file.close()
        super().destroy_node()

def main(args=None):
    rclpy.init(args=args)
    node = KinematicsRecorder()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()

