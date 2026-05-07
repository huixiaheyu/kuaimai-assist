# remote-print

远程打印服务与客户端示例目录，基于 Python / Flask。

## 文件说明

- [print_server.py](print_server.py)：打印任务中转服务
- [pc_client.py](pc_client.py)：电脑端示例
- [android_client.py](android_client.py)：移动端示例
- [print_demo.py](print_demo.py)：演示脚本

## 接口概览

- `POST /register_computer`
- `POST /send_print_task`
- `GET /get_print_task`
