# ros2_cmd_vel_monitor

ROS 2 の速度指令 `/cmd_vel` を監視し、現在の指令状態を `/cmd_vel_activity` に通知する Python パッケージです。

このパッケージは**速度指令**を判定するものであり、ロボットが実際に動いているかどうかは測定しません。また、ロボットを自動停止させる機能はありません。

## 動作環境

- Ubuntu 24.04
- ROS 2 Jazzy
- Python 3
- `colcon`

## 機能

`/cmd_vel` で受信した並進速度と角速度から、以下の状態を判定します。

| 状態 | 意味 |
| --- | --- |
| `MOVING` | 並進速度または角速度の大きさが `0.01` を超えている |
| `IDLE` | 有効な速度指令を受信し、並進速度と角速度の大きさがともに `0.01` 以下である |
| `STALE` | 指令がまだ届いていないか、最後の受信から 1 秒を超えた |
| `INVALID` | 速度指令に `NaN` または無限大が含まれている |

判定結果は約 0.2 秒ごとに配信されます。`MOVING` と `IDLE` の判定は受信した**指令値**について行います。

## トピック

| 方向 | トピック名 | メッセージ型 | 内容 |
| --- | --- | --- | --- |
| Subscribe | `/cmd_vel` | `geometry_msgs/msg/Twist` | 並進速度・角速度の指令を受信 |
| Publish | `/cmd_vel_activity` | `std_msgs/msg/String` | 判定状態を配信 |

## インストール

ROS 2 Jazzy と `colcon` を使用できる環境で、以下を実行します。

```console
$ git clone https://github.com/s25c1040qf-hub/kadai2.git
$ cd kadai2/ros2_ws
$ source /opt/ros/jazzy/setup.bash
$ colcon build --packages-select ros2_cmd_vel_monitor
$ source install/setup.bash
```

## 起動

ビルド後、同じターミナルでノードを起動します。

```console
$ ros2 run ros2_cmd_vel_monitor cmd_vel_monitor
```

速度指令がまだ届いていない場合、例えば次のようなログが表示されます。

```text
CmdVel Monitor started
State: STALE
```

停止するには `Ctrl + C` を押してください。

## 動作確認

**実機に接続されていないテスト用の ROS 2 環境**で次の操作を行ってください。速度指令を送ると、接続中のロボットが動作する可能性があります。

### 1. 状態を表示する

ノードは起動したまま、別のターミナルを開きます。

```console
$ source /opt/ros/jazzy/setup.bash
$ ros2 topic echo /cmd_vel_activity
```

受信前は、以下のように表示されます。

```text
data: STALE
---
```

### 2. 移動指令を送る

さらに別のターミナルを開き、次を実行します。

```console
$ source /opt/ros/jazzy/setup.bash
$ ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.5}, angular: {z: 0.0}}"
```

この指令が受信されると `MOVING`、送信が止まり 1 秒を超えると `STALE` になります。`MOVING` は短時間しか表示されないので、状態表示用ターミナルを確認してください。

### 3. 停止指令を送る

```console
$ ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.0}, angular: {z: 0.0}}"
```

受信直後は `IDLE`、指令が途絶えると `STALE` になります。

## テスト

リポジトリの `ros2_ws` ディレクトリで実行します。

```console
$ source /opt/ros/jazzy/setup.bash
$ colcon build --packages-select ros2_cmd_vel_monitor
$ colcon test --packages-select ros2_cmd_vel_monitor
$ colcon test-result --all --verbose
```

テストの結果を確認し、必要に応じて修正してください。GitHub Actions の実行結果もリポジトリの **Actions** タブで確認できます。

## ライセンス

MIT License。全文は [LICENSE](LICENSE) を参照してください。

## 著作権

Copyright (c) 2026 Kanki Kuruma （来馬寛生）
