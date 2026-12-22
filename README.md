#~~cmd_vel_monitor

##~~要

ros~~cmd_vel_monitorは、ROS 2の速度~~を監視するパ~~ージです。

`/cmd_vel`トピ~~からロボットの~~指令を受信し、
指令の状態~~定して`/cmd_vel_activity`トピックに~~します。

移~~令の~~や、速度指令が~~れたことを確認できます。

このパ~~ージは速度指令を監~~るものであり、
ロボ~~が実際に移動しているかを~~するものではありません。

##~~作環境

-~~buntu 24.04
- ROS ~~Jazzy
- Python 3

## 機能

受~~た速度指令から、以下の4~~状態~~定します。

| 状態 | 説明 |
|~~-|---|
| MOVING |~~動指令がある |
| IDLE | 停止指令~~る |
| STALE | 速度指令が一定時間~~ていない |
| INVALID | 速度~~に不正な数値が含ま~~いる |

速度指令を~~以上受信~~かった場合は、
STALEと判定します。

また、~~速度または角速度の~~さが0.01を超えた場合~~MOVINGと判定します。

判~~果は0.2秒間隔で配信されます。

## 使用~~トピック

###~~ubscriber

- トピック名: `/cmd~~el`
- メッセージ型: `geometry_msgs/msg~~wist`

ロ~~トの並進速度と角速度の~~を受信します。

### Publisher

-~~ピック名: `/cmd_vel_activity`
- メッ~~ジ型: `std_msgs/msg/String`

判~~た状態を文字列として配~~ます。

## インストール方法

ROS 2 Jazzy~~ンストールされた~~で実行してください。

リポジトリ~~ローンします。

```bash
$~~it clone https://github.com/s25c1~~0qf-h~~/kadai2.git
```

ディ~~トリに移動します。

```bash
$~~d kadai2/ros2_ws
```

ROS 2~~境を読み込みます。

```~~sh
$ source /opt/ros~~azzy/setup.bash
```

パッケージをビル~~ます。

```bash
$ colcon build --pac~~ges-select ros~~~md_vel_monitor
```

ビルド~~パッケージを読み込みます。

```bash
$ source install/setup.bash~~``

##~~行方法

以下のコマンドでノード~~動します。

```bash
$~~os2 run ros2_cmd_vel_monitor cmd_~~l_monitor
```

正常に起動すると、以下のような~~が表示されます。

```text
CmdVel Monitor started
State: STALE~~``

終了するときは`Ctrl + C`~~してください。

## 使用~~
### 1. 判定結果を確認~~

別のターミナルを~~、ROS 2の環境を読み込みます。

```bash
$ source /opt/ros/j~~zy/setup.bash
```

次~~マンドを実行します。

```bash
$ ros2 topic echo /cmd_vel_activity~~``

### 2. 移動指令を送信する

さらに別~~ーミナルで以下を実行します。

```bash~~ source /opt/ros/jaz~~/setup.bash
```

```bash
$ ros2 t~~ic~~ub --once /cmd_vel geometry_msgs/~~g/Twist "{linear: {x: 0.5}, angul~~: {~~~0.0}}"
```

速度~~が受~~れると、以下の状態が配~~れます。

```text
data: MOVING
``~~
その後、速度指令が途~~ると以下の状態になります。

```text
data~~STALE
```

### 3.~~止指令を送信する

以下を~~します。

```bash
$ ros2 topic pub~~-once /cmd_vel geometry_msgs/msg/~~ist "{linear~~{x: 0.0}, angular: {~~ 0.0}}"
```

停止指~~受信すると、~~の状態が配信されます。

```~~xt
data: IDLE
```

これ~~通信確認は、実際~~ボットを接~~ていない
テスト用のROS 2環境~~行してください。

## テスト

パッケージのテストは以下のコ~~ドで実行できます。

```bash
$~~d kadai2/ros2_ws~~``

```bash
$ colcon test --packa~~s-select~~os2_cmd_vel_monitor
```

テスト~~は~~のコマンドで確認できます。

```bash
$ colcon test-result --all --verbos~~```

## 注意事項

- このパッケ~~は速度指令を監視~~ためのものです。
- ロ~~トの実~~移動~~は検出でき~~ん。
- 異常を~~しても、ロボットを~~停止する機能はありません。

## ライ~~ス

このパッケージはMIT License~~開します。

詳細~~LICENSE](LICENSE)を参照してください~~
## 著作権

Copyright (c) 2026 Kanki Kuruma （来馬寛生）
