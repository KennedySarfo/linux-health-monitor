#!/usr/bin/env python3
"""Linux health monitor: logs CPU, memory, disk, uptime and load, and flags high readings."""

import os
import shutil
import time
from datetime import datetime
from pathlib import Path

# A reading at or above its limit (in percent) is marked as a WARNING.
LIMITS = {"CPU": 85, "Memory": 85, "Disk": 80}
LOG_FILE = Path(__file__).resolve().parent / "health.log"


def read_cpu_times():
    """Return (idle, total) CPU time since boot, from the first line of /proc/stat."""
    with open("/proc/stat") as f:
        # Fields: user nice system idle iowait irq softirq steal
        times = [int(n) for n in f.readline().split()[1:9]]
    return times[3] + times[4], sum(times)


def cpu_percent():
    """Compare two readings one second apart to get current CPU usage."""
    idle1, total1 = read_cpu_times()
    time.sleep(1)
    idle2, total2 = read_cpu_times()
    total = total2 - total1
    if total == 0:
        return 0.0
    return 100 * (1 - (idle2 - idle1) / total)


def memory_percent():
    """Work out used memory from /proc/meminfo."""
    info = {}
    with open("/proc/meminfo") as f:
        for line in f:
            name, value = line.split(":")
            info[name] = int(value.split()[0])
    return 100 * (1 - info["MemAvailable"] / info["MemTotal"])


def disk_percent():
    """Return how full the main disk (/) is."""
    disk = shutil.disk_usage("/")
    return 100 * disk.used / disk.total


def uptime_hours():
    """Return hours since the system started."""
    with open("/proc/uptime") as f:
        seconds = float(f.read().split()[0])
    return seconds / 3600


def load_average():
    """Return the average system load over the last minute."""
    return os.getloadavg()[0]


def main():
    readings = {
        "CPU": cpu_percent(),
        "Memory": memory_percent(),
        "Disk": disk_percent(),
    }
    high = [name for name, value in readings.items() if value >= LIMITS[name]]
    status = "WARNING: high " + ", ".join(high) if high else "OK"
    values = " | ".join(f"{name} {value:.1f}%" for name, value in readings.items())
    line = f"{datetime.now():%Y-%m-%d %H:%M:%S} | {values} | Uptime {uptime_hours():.1f}h | Load {load_average():.2f} | {status}"

    print(line)
    with open(LOG_FILE, "a") as log:
        log.write(line + "\n")


if __name__ == "__main__":
    main()

