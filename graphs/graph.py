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

        data = cursor.fetchall()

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
            label="CPU Usage (%)",
            linewidth=2
        )

        plt.plot(
            timestamps,
            ram,
            label="RAM Usage (%)",
            linewidth=2
        )

        plt.plot(
            timestamps,
            disk,
            label="Disk Usage (%)",
            linewidth=2
        )

        plt.title("Historical System Resource Usage")

        plt.xlabel("Time")

        plt.ylabel("Usage (%)")

        plt.xticks(rotation=45)

        plt.grid(True)

        plt.legend()

        plt.tight_layout()

        plt.show()