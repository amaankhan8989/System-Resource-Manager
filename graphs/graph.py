"""
Graph Module

Displays historical CPU, RAM and Disk usage.
"""

import sqlite3
import matplotlib.pyplot as plt


class ResourceGraph:

    def show_graph(self):

        connection = sqlite3.connect("data/system_monitor.db")
        cursor = connection.cursor()

        cursor.execute("""
            SELECT timestamp, cpu, ram, disk
            FROM system_metrics
            ORDER BY id
        """)

        data = cursor.fetchall()[-20:]

        connection.close()

        if len(data) == 0:
            print("No data available.")
            return

        timestamps = [row[0].split(" ")[1] for row in data]
        cpu = [row[1] for row in data]
        ram = [row[2] for row in data]
        disk = [row[3] for row in data]

        plt.figure(figsize=(12,6))

        plt.plot(
            timestamps,
            cpu,
            marker="o",
            markersize=4,
            label="CPU Usage (%)",
            linewidth=2
        )

        plt.plot(
            timestamps,
            ram,
            marker="o",
            markersize=4,
            label="RAM Usage (%)",
            linewidth=2
        )

        plt.plot(
            timestamps,
            disk,
            marker="o",
            markersize=4,
            label="Disk Usage (%)",
            linewidth=2
        )

        plt.title("Historical System Resource Usage")

        plt.xlabel("Time")

        plt.ylabel("Usage (%)")

        plt.xticks(
            range(0, len(timestamps), 2),
            timestamps[::2],
            rotation=45
        )

        plt.grid(True)

        plt.legend()

        plt.tight_layout()

        plt.show()