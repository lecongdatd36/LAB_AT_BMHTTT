from pathlib import Path
import logging
import time
import psutil

LOG = Path(__file__).resolve().parent / "system_monitor.log"

logging.basicConfig(
    filename=LOG,
    filemode="w",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    encoding="utf-8"
)


def monitor_system():
    for sample in range(1, 4):
        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory().percent
        disk = psutil.disk_usage(Path.home().anchor).percent
        network = psutil.net_io_counters()

        logging.info(f"Sample {sample}")
        logging.info(f"CPU: {cpu}%")
        logging.info(f"Memory: {memory}%")
        logging.info(f"Disk: {disk}%")
        logging.info(f"Network sent: {network.bytes_sent} bytes")
        logging.info(f"Network recv: {network.bytes_recv} bytes")

        logging.info("Processes:")
        for index, process in enumerate(psutil.process_iter(["pid", "name"])):
            if index >= 5:
                break
            logging.info(f"PID: {process.info['pid']} - Name: {process.info['name']}")

        print(f"Sample {sample} completed")

        if sample < 3:
            time.sleep(10)

    print("Saved:", LOG.name)


if __name__ == "__main__":
    monitor_system()