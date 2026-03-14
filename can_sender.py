# can_sender.py
import csv
import socket
import time
from pathlib import Path
from typing import Dict, Optional, List

import config


class CANLogger:
    def __init__(self, save_log: bool, log_dir: Path, tx_filename: str, rx_filename: str):
        self.save_log = save_log
        self.log_dir = log_dir
        self.tx_path = log_dir / tx_filename
        self.rx_path = log_dir / rx_filename

        self.tx_file = None
        self.rx_file = None
        self.tx_writer = None
        self.rx_writer = None

        if self.save_log:
            self.log_dir.mkdir(parents=True, exist_ok=True)

            self.tx_file = open(self.tx_path, "w", newline="", encoding="utf-8")
            self.rx_file = open(self.rx_path, "w", newline="", encoding="utf-8")

            self.tx_writer = csv.writer(self.tx_file)
            self.rx_writer = csv.writer(self.rx_file)

            self.tx_writer.writerow([
                "timestamp",
                "can_id",
                "d0", "d1", "d2", "d3", "d4", "d5", "d6"
            ])

            self.rx_writer.writerow([
                "timestamp",
                "can_id",
                "sampling_period_ms",
                "d0", "d1", "d2", "d3", "d4", "d5"
            ])

    def log_tx(self, timestamp: float, can_id: int, data: List[int]):
        if self.save_log and self.tx_writer is not None:
            self.tx_writer.writerow([timestamp, can_id, *data])
            self.tx_file.flush()

    def log_rx(self, timestamp: float, can_id: int, sampling_period_ms: Optional[float], data: List[int]):
        if self.save_log and self.rx_writer is not None:
            self.rx_writer.writerow([timestamp, can_id, sampling_period_ms, *data])
            self.rx_file.flush()

    def close(self):
        if self.tx_file:
            self.tx_file.close()
        if self.rx_file:
            self.rx_file.close()


class NRSCANSender:
    def __init__(self):
        self.sock: Optional[socket.socket] = None
        self.buf_size = config.BUF_SIZE
        self.last_time: Dict[int, float] = {}

        self.sendbuf = bytearray(config.DEFAULT_SENDBUF)

        self.logger = CANLogger(
            save_log=config.SAVE_LOG,
            log_dir=config.LOG_DIR,
            tx_filename=config.TX_LOG_FILENAME,
            rx_filename=config.RX_LOG_FILENAME
        )

    def connect(self, ip: str, port: int):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.settimeout(config.SOCKET_TIMEOUT_SEC)
        self.sock.connect((ip, port))
        print(f"TCP/IP was connected: {ip}:{port}")

    def close(self):
        try:
            if self.sock is not None:
                self.sock.close()
        finally:
            self.logger.close()

    def build_send_buffer(self, can_id: int, data: List[int]) -> bytearray:
        if not (0 <= can_id <= 255):
            raise ValueError("CAN_ID must be in [0, 255].")
        if len(data) != 7:
            raise ValueError("CAN_DATA must have exactly 7 bytes.")
        if any((x < 0 or x > 255) for x in data):
            raise ValueError("All CAN_DATA values must be in [0, 255].")

        buf = bytearray(config.DEFAULT_SENDBUF)
        buf[6] = can_id
        for i in range(7):
            buf[7 + i] = data[i]
        return buf

    def send_once(self, can_id: int, data: List[int]):
        if self.sock is None:
            raise RuntimeError("Socket is not connected.")

        self.sendbuf = self.build_send_buffer(can_id, data)
        bytes_sent = self.sock.send(self.sendbuf)

        timestamp = time.time()
        self.logger.log_tx(timestamp, can_id, data)

        if config.PRINT_TX:
            print(f"Bytes Sent: {bytes_sent}")
            print(
                "TX -> ID:{:02x} : {:02x}, {:02x}, {:02x}, {:02x}, {:02x}, {:02x}, {:02x}".format(
                    self.sendbuf[6],
                    self.sendbuf[7], self.sendbuf[8], self.sendbuf[9],
                    self.sendbuf[10], self.sendbuf[11], self.sendbuf[12],
                    self.sendbuf[13]
                )
            )

    def recv_once(self):
        if self.sock is None:
            raise RuntimeError("Socket is not connected.")

        try:
            recvmsg = self.sock.recv(self.buf_size)
        except socket.timeout:
            return None
        except BlockingIOError:
            return None

        if not recvmsg:
            print("Connection closed by peer.")
            return None

        if len(recvmsg) < self.buf_size:
            print(f"Warning: received short packet ({len(recvmsg)} bytes).")
            return None

        recvmsg = bytearray(recvmsg)

        # Original C++:
        # id = recvmsg[4]
        # data = recvmsg[6:12]  -> 6 bytes
        can_id = int(recvmsg[4])
        data = [int(recvmsg[i]) for i in range(6, 12)]

        current_time = time.time()
        sampling_period_ms = None

        if can_id in self.last_time:
            elapsed_sec = current_time - self.last_time[can_id]
            sampling_period_ms = elapsed_sec * 1000.0

        self.last_time[can_id] = current_time

        self.logger.log_rx(current_time, can_id, sampling_period_ms, data)

        if config.PRINT_RX:
            if sampling_period_ms is not None:
                print(f"Sampling period for ID {can_id}: {sampling_period_ms:.3f} ms")
            print(
                f"RX <- ID: {can_id}, Data: {data[0]}, {data[1]}, {data[2]}, {data[3]}, {data[4]}, {data[5]}"
            )

        return {
            "timestamp": current_time,
            "can_id": can_id,
            "sampling_period_ms": sampling_period_ms,
            "data": data
        }


def interactive_input():
    while True:
        try:
            can_id = int(input("Select the CAN ID (DEC): ").strip())
            break
        except ValueError:
            print("Invalid CAN ID. Please enter an integer.")

    data = []
    print("Type 7 data bytes to send (DEC, each 0~255):")
    for i in range(7):
        while True:
            try:
                val = int(input(f"Data[{i}]: ").strip())
                if 0 <= val <= 255:
                    data.append(val)
                    break
                print("Value must be 0~255.")
            except ValueError:
                print("Invalid input. Please enter an integer.")

    print(f"Selected -> ID:{can_id}, Data:{data}")
    send_ok = input("Send? (yes:1, no:0) -> ").strip()

    if send_ok == "1":
        return can_id, data
    return interactive_input()


def main():
    sender = NRSCANSender()

    try:
        sender.connect(config.TCP_IP, config.TCP_PORT)

        if config.AUTO_SEND_ON_START:
            sender.send_once(config.CAN_ID, config.CAN_DATA)
        else:
            can_id, data = interactive_input()
            sender.send_once(can_id, data)

        loop_period = 1.0 / config.LOOP_FREQUENCY_HZ if config.LOOP_FREQUENCY_HZ > 0 else 0.0

        print("Start receiving... Press Ctrl+C to stop.")
        while True:
            loop_start = time.perf_counter()

            sender.recv_once()

            elapsed = time.perf_counter() - loop_start
            sleep_time = loop_period - elapsed
            if sleep_time > 0:
                time.sleep(sleep_time)

    except KeyboardInterrupt:
        print("\nStopped by user.")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        sender.close()


if __name__ == "__main__":
    main()