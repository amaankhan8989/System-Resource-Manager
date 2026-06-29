"""
Process Monitor Module

Retrieves information about running processes.
"""

import psutil


class ProcessMonitor:

    def get_top_processes(self, limit=10):
        """
        Returns the top processes sorted by memory usage.
        """

        processes = []

        for process in psutil.process_iter(
            ["pid", "name", "cpu_percent", "memory_percent"]
        ):

            try:

                info = process.info

                processes.append({
                    "pid": info["pid"],
                    "name": info["name"],
                    "cpu": round(info["cpu_percent"], 1),
                    "memory": round(info["memory_percent"], 2)
                })

            except (
                psutil.NoSuchProcess,
                psutil.AccessDenied,
                psutil.ZombieProcess
            ):
                pass

        processes.sort(
            key=lambda process: process["memory"],
            reverse=True
        )

        return processes[:limit]