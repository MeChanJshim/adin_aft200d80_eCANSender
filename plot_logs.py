# plot_logs.py
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

import config


def plot_tx_log(tx_csv: Path):
    if not tx_csv.exists():
        print(f"TX log not found: {tx_csv}")
        return

    df = pd.read_csv(tx_csv)
    if df.empty:
        print("TX log is empty.")
        return

    df["t_rel"] = df["timestamp"] - df["timestamp"].iloc[0]

    plt.figure(figsize=(10, 4))
    plt.plot(df["t_rel"], df["can_id"], marker="o", linestyle="-")
    plt.xlabel("Time [s]")
    plt.ylabel("CAN ID")
    plt.title("TX CAN ID over time")
    plt.grid(True)

    if config.PLOT_SAVE:
        config.PLOT_DIR.mkdir(parents=True, exist_ok=True)
        plt.savefig(config.PLOT_DIR / "tx_can_id.png", dpi=150)

    if config.PLOT_SHOW:
        plt.show()
    else:
        plt.close()

    # Plot data bytes
    plt.figure(figsize=(12, 6))
    for i in range(7):
        plt.plot(df["t_rel"], df[f"d{i}"], label=f"d{i}")
    plt.xlabel("Time [s]")
    plt.ylabel("Value")
    plt.title("TX Data Bytes")
    plt.legend()
    plt.grid(True)

    if config.PLOT_SAVE:
        config.PLOT_DIR.mkdir(parents=True, exist_ok=True)
        plt.savefig(config.PLOT_DIR / "tx_data.png", dpi=150)

    if config.PLOT_SHOW:
        plt.show()
    else:
        plt.close()


def plot_rx_log(rx_csv: Path):
    if not rx_csv.exists():
        print(f"RX log not found: {rx_csv}")
        return

    df = pd.read_csv(rx_csv)
    if df.empty:
        print("RX log is empty.")
        return

    df["t_rel"] = df["timestamp"] - df["timestamp"].iloc[0]

    # Sampling period
    if "sampling_period_ms" in df.columns:
        df_sp = df.dropna(subset=["sampling_period_ms"])
        if not df_sp.empty:
            plt.figure(figsize=(10, 4))
            for can_id in sorted(df_sp["can_id"].unique()):
                sub = df_sp[df_sp["can_id"] == can_id]
                plt.plot(sub["t_rel"], sub["sampling_period_ms"], marker=".", linestyle="-", label=f"ID {can_id}")
            plt.xlabel("Time [s]")
            plt.ylabel("Sampling Period [ms]")
            plt.title("RX Sampling Period by CAN ID")
            plt.legend()
            plt.grid(True)

            if config.PLOT_SAVE:
                config.PLOT_DIR.mkdir(parents=True, exist_ok=True)
                plt.savefig(config.PLOT_DIR / "rx_sampling_period.png", dpi=150)

            if config.PLOT_SHOW:
                plt.show()
            else:
                plt.close()

    # Received data bytes
    plt.figure(figsize=(12, 6))
    for i in range(6):
        plt.plot(df["t_rel"], df[f"d{i}"], label=f"d{i}")
    plt.xlabel("Time [s]")
    plt.ylabel("Value")
    plt.title("RX Data Bytes")
    plt.legend()
    plt.grid(True)

    if config.PLOT_SAVE:
        config.PLOT_DIR.mkdir(parents=True, exist_ok=True)
        plt.savefig(config.PLOT_DIR / "rx_data.png", dpi=150)

    if config.PLOT_SHOW:
        plt.show()
    else:
        plt.close()


def main():
    tx_csv = config.LOG_DIR / config.TX_LOG_FILENAME
    rx_csv = config.LOG_DIR / config.RX_LOG_FILENAME

    plot_tx_log(tx_csv)
    plot_rx_log(rx_csv)


if __name__ == "__main__":
    main()