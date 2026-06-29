"""
Database Module

Stores historical system resource usage.
"""

import sqlite3
from datetime import datetime


class Database:

    def __init__(self, db_name="data/system_monitor.db"):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()

        self.create_table()

    def create_table(self):
        """Creates the metrics table."""

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS system_metrics(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                cpu REAL,
                ram REAL,
                disk REAL
            )
        """)

        self.connection.commit()

    def insert_metrics(self, cpu, ram, disk):
        """Insert one system snapshot."""

        self.cursor.execute("""
            INSERT INTO system_metrics(timestamp,cpu,ram,disk)
            VALUES(?,?,?,?)
        """, (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            cpu,
            ram,
            disk
        ))

        self.connection.commit()

    def get_all_metrics(self):

        self.cursor.execute("""
            SELECT * FROM system_metrics
        """)

        return self.cursor.fetchall()

    def close(self):
        self.connection.close()