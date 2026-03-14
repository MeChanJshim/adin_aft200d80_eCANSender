# config.py
from pathlib import Path

# =========================
# Network / TCP settings
# =========================
TCP_IP = "192.168.0.44"     # eCAN IP: Must be set
TCP_PORT = 4001             # eCAN PORT: Fixed
BUF_SIZE = 14               # CAN buffer size: Fixed
SOCKET_TIMEOUT_SEC = 1.0  

# =========================
# Loop settings
# =========================
LOOP_FREQUENCY_HZ = 2000.0   # read loop frequency
PRINT_RX = True              # print received packets
PRINT_TX = True              # print transmitted packet
AUTO_SEND_ON_START = True    # send one CAN packet automatically at startup

# =========================
# CAN send settings
# C++ code:
# sendbuf[6] = CAN ID
# sendbuf[7:14] = 7 data bytes
# =========================
CAN_ID = 1
CAN_DATA = [3, 1, 0, 0, 0, 0, 0]   # must be length 7, values 0~255

# Default frame header from original C++ code
DEFAULT_SENDBUF = [
    0x04, 0x00, 0x00, 0x01,
    0x02, 0x06, 0x01, 0x03,
    0x01, 0x00, 0x00, 0x00,
    0x00, 0x00
]

# =========================
# Logging settings
# =========================
SAVE_LOG = True
LOG_DIR = Path("./logs")
TX_LOG_FILENAME = "tx_log.csv"
RX_LOG_FILENAME = "rx_log.csv"

# =========================
# Plot settings
# =========================
PLOT_SHOW = True
PLOT_SAVE = False
PLOT_DIR = Path("./plots")