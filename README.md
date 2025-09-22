# accelaration\_recorder

`accelaration_recorder` は、ROS 2 上で車両運動（位置と加速度）を記録し、CSV ファイルに保存するノードです。Autoware の状態に基づいてデータを収集し、走行中の加速度データを効率的に保存できます。

また加速度データを色情報としてxy平面にプロットするplot.pyと危険と考えられるブレーキが記録された回数をまとめるsummarize.pyを同梱しています。

---

## 機能概要

* Autoware の状態を購読し、**DRIVING** 状態のみ記録。
* `Odometry` メッセージから車両位置 (x, y) を取得。
* `VehicleKinematics` メッセージから加速度を取得。
* `timestamp, x, y, acceleration` の形式で CSV に保存。
* 出力ファイルは `YYYYMMDDHHMM.csv` の形式で保存される。

---

## メインファイル構成

```
accelaration_recorder/
├── accelaration_recorder.py  # メインスクリプト
├── config.yaml               # 設定ファイル
└── README.md                 # 本ファイル
```

---

## 設定ファイル (config.yaml)

以下のパラメータを指定します。

```yaml
output_dir: "/home/sit/acceleration_recorder/csv/"              # CSV の出力先ディレクトリ
kinematics_topic: "/localization/kinematic_state"        # Odometry トピック名
accel_topic: "/api/vehicle/kinematics"  # VehicleKinematics トピック名
```

---

## 実行方法

1. メッセージの型を含むワークスペースのsetup.bashをsourceしてください。

2. config.yaml を編集し、トピック名や出力先を環境に合わせて変更してください。

3. 実行：

```bash
python accelaration_recorder accelaration_recorder.py
```

---

## 出力フォーマット

生成される CSV は以下の形式です：

```
timestamp, x, y, acceleration
1695638492.123, 10.23, 5.67, 0.12
1695638492.456, 10.25, 5.70, 0.15
...
```

* `timestamp`: UNIX 時間 (秒)
* `x, y`: 車両の位置
* `acceleration`: 車両の前後方向加速度

---

## 注意事項

* Autoware の状態が **DRIVING** の間のみ記録されます。
* 長時間の記録では CSV ファイルが大きくなるため、適切にログ管理してください。
* summarize.pyはカレントディレクトリの既存のresult.jsonを警告なく上書きします。
* summarize.pyはcsvの保存ディレクトリを読んで集計する構造になっています。
