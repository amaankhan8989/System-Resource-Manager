"""
System Monitor Module

Collects real-time system resource information.
"""

import time
import psutil


class SystemMonitor:
    """Collects system resource information."""

    def __init__(self):
        self.boot_time = psutil.boot_time()

    def get_cpu_usage(self) -> float:
        """Returns current CPU usage percentage."""
        return round(psutil.cpu_percent(interval=None), 1)

    def get_memory_usage(self) -> dict:
        """Returns memory information."""
        memory = psutil.virtual_memory()

        return {
            "total": round(memory.total / (1024 ** 3), 2),
            "used": round(memory.used / (1024 ** 3), 2),
            "available": round(memory.available / (1024 ** 3), 2),
            "percent": round(memory.percent, 1)
        }

    def get_disk_usage(self) -> dict:
        """Returns disk information."""
        disk = psutil.disk_usage("C:\\")

        return {
            "total": round(disk.total / (1024 ** 3), 2),
            "used": round(disk.used / (1024 ** 3), 2),
            "free": round(disk.free / (1024 ** 3), 2),
            "percent": round(disk.percent, 1)
        }

    def get_network_usage(self) -> dict:
        """Returns network usage in MB."""
        network = psutil.net_io_counters()

        return {
            "sent": round(network.bytes_sent / (1024 ** 2), 2),
            "received": round(network.bytes_recv / (1024 ** 2), 2)
        }

    def get_battery_status(self) -> dict:
        """Returns battery information."""
        battery = psutil.sensors_battery()

        if battery is None:
            return {
                "available": False
            }

        return {
            "available": True,
            "percent": battery.percent,
            "plugged": battery.power_plugged
        }

    def get_system_uptime(self) -> str:
        """Returns formatted system uptime."""
        uptime = int(time.time() - self.boot_time)

        hours = uptime // 3600
        days = hours // 24
        hours = hours % 24
        minutes = (uptime % 3600) // 60

        return f"{days} Days {hours} Hours {minutes} Minutes"

    def get_system_snapshot(self) -> dict:
        """Returns all system information."""

        return {
            "cpu": self.get_cpu_usage(),
            "memory": self.get_memory_usage(),
            "disk": self.get_disk_usage(),
            "network": self.get_network_usage(),
            "battery": self.get_battery_status(),
            "uptime": self.get_system_uptime()
        }