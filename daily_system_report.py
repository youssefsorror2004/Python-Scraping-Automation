import os
import sys
import shutil
import platform
from datetime import datetime

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(SCRIPT_DIR, "execution_log.txt")


def get_os_name():
    if platform.system() == "Windows" and sys.getwindowsversion().build >= 22000:
        return "Windows 11"
    return f"{platform.system()} {platform.release()}"


def log_system_report():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total, used, free = shutil.disk_usage(SCRIPT_DIR)
    total_gb = total / (1024 ** 3)
    used_gb = used / (1024 ** 3)
    free_gb = free / (1024 ** 3)

    entry = (
        f"[{now}] Scheduled Task Executed Successfully\n"
        f"  System : {get_os_name()}\n"
        f"  Disk   : Total {total_gb:.2f} GB | Used {used_gb:.2f} GB | Free {free_gb:.2f} GB\n"
        f"{'-' * 60}\n"
    )

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(entry)

    print(entry)


if __name__ == "__main__":
    log_system_report()