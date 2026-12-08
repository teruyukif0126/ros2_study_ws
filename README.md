# ros2_study_ws

ROS 2の学習記録をまとめたワークスペースです。
2026年12月の学習計画（ROS 2の4大通信＝Topic / Service / Action / Parameter の使い分けを設計レベルで理解する）に沿って、日ごとに作ったコードを残しています。

学習の過程はブログでも記録しています：[針崎Lab（harizaki.net）](https://harizaki.net/)

## 学習記録

| 日付 | テーマ | 内容 |
|---|---|---|
| 2026-12-02 | ワークスペース・パッケージ作成 | `colcon build` と `setup.py` の構造理解。起動確認用の `hello` ノードを作成 |
| 2026-12-03 | Topic（Publisher / Subscriber） | `std_msgs/String` を `chatter` トピックでやり取りする `talker` / `listener` ノードを実装 |

## パッケージ構成

```
ros2_study_ws/
└── src/
    └── my_first_pkg/          # ament_python パッケージ（依存: rclpy）
        ├── package.xml
        ├── setup.py           # console_scripts にノードを登録
        └── my_first_pkg/
            ├── hello_node.py
            ├── talker_node.py
            └── listener_node.py
```

## ノード一覧

| 実行名 | ファイル | 役割 |
|---|---|---|
| `hello` | `hello_node.py` | 起動して `Hello ROS 2! ワークスペース起動成功！` をログに出すだけの最小ノード |
| `talker` | `talker_node.py` | Publisher。1.0秒ごとに `Hello Topic! count=N`（Nは0から加算）を `chatter` トピックへ送信 |
| `listener` | `listener_node.py` | Subscriber。`chatter` トピックを受信し、`受信: "..."` とログに出力 |

## 動かし方

前提：ROS 2 と colcon が使える環境

```bash
cd ros2_study_ws
colcon build
source install/setup.bash
```

起動確認（12/2分）:

```bash
ros2 run my_first_pkg hello
```

Topic通信（12/3分）は、ターミナルを2つ使います。どちらも先に `source install/setup.bash` を実行してください。

ターミナル1（送信側）:

```bash
ros2 run my_first_pkg talker
# 送信: "Hello Topic! count=0"
# 送信: "Hello Topic! count=1"
# ...
```

ターミナル2（受信側）:

```bash
ros2 run my_first_pkg listener
# 受信: "Hello Topic! count=0"
# 受信: "Hello Topic! count=1"
# ...
```

## ライセンス

Apache-2.0（`src/my_first_pkg/LICENSE` を参照）
