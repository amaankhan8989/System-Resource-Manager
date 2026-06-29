import sys

from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QProgressBar,
    QPushButton,
    QTextEdit,
    QLineEdit,
    QListWidget,
)
from database.database import Database
from PyQt6.QtCore import Qt, QTimer
from graphs.graph import ResourceGraph
from monitor.system_monitor import SystemMonitor
from monitor.process_monitor import ProcessMonitor
from ai.ai_assistant import AIAssistant


class Dashboard(QWidget):

    def __init__(self):
        super().__init__()
        self.database = Database()
        self.monitor = SystemMonitor()
        self.process_monitor = ProcessMonitor()
        self.ai = AIAssistant()
        self.graph = ResourceGraph()

        self.setWindowTitle("AI System Resource Monitor")
        self.resize(850, 800)

        layout = QVBoxLayout()
        layout.setSpacing(12)
        layout.setContentsMargins(15,15,15,15)

        title = QLabel("AI SYSTEM RESOURCE MONITOR")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            padding:10px;
            """)
        layout.addWidget(title)

        # CPU
        self.cpu_label = QLabel()
        self.cpu_bar = QProgressBar()

        layout.addWidget(self.cpu_label)
        layout.addWidget(self.cpu_bar)

        # RAM
        self.ram_label = QLabel()
        self.ram_bar = QProgressBar()

        layout.addWidget(self.ram_label)
        layout.addWidget(self.ram_bar)

        # DISK
        self.disk_label = QLabel()
        self.disk_bar = QProgressBar()

        layout.addWidget(self.disk_label)
        layout.addWidget(self.disk_bar)

        # ===================== SYSTEM HEALTH =====================

        self.health_label = QLabel("🟢 System Status: Healthy")

        self.health_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.health_label.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
            padding:8px;
            border:2px solid gray;
            border-radius:8px;
        """)

        layout.addWidget(self.health_label)

        # AI Question

        layout.addWidget(QLabel("🤖 Intelligent Performance Analysis"))

        self.question = QLineEdit()

        self.question.setPlaceholderText(
            "Example: Why is my RAM usage high?"
        )

        layout.addWidget(self.question)

        self.button = QPushButton("Analyze")

        layout.addWidget(self.button)

        self.graph_button = QPushButton("📈 Show History Graph")

        layout.addWidget(self.graph_button)

        self.graph_button.clicked.connect(
            self.graph.show_graph
        )

        self.answer = QTextEdit()
        self.answer.setAcceptRichText(True)
        self.answer.setStyleSheet("""
        font-size:13px;
        padding:10px;
        """)

        self.answer.setReadOnly(True)

        self.answer.setMinimumHeight(320)
        layout.addWidget(self.answer, 1)

        self.setLayout(layout)

        self.button.clicked.connect(self.ask_ai)

        self.timer = QTimer()

        self.timer.timeout.connect(self.update_stats)

        self.timer.start(1000)

        self.log_timer = QTimer()

        self.log_timer.timeout.connect(self.log_data)
        
        self.log_timer.start(5000)

        self.update_stats()

    def update_stats(self):

        snapshot = self.monitor.get_system_snapshot()

        cpu = snapshot["cpu"]
        ram = snapshot["memory"]["percent"]
        disk = snapshot["disk"]["percent"]

        self.cpu_label.setText(f"CPU Usage : {cpu}%")
        self.cpu_bar.setValue(int(cpu))

        self.ram_label.setText(f"RAM Usage : {ram}%")
        self.ram_bar.setValue(int(ram))

        self.disk_label.setText(f"Disk Usage : {disk}%")
        self.disk_bar.setValue(int(disk))

        # Overall Health

        if cpu < 50 and ram < 70:
            self.health_label.setText("🟢 System Status: Healthy")

        elif cpu < 80 and ram < 85:
            self.health_label.setText("🟡 System Status: Moderate Load")

        else:
            self.health_label.setText("🔴 System Status: High Load")

    def log_data(self):

        snapshot = self.monitor.get_system_snapshot()

        self.database.insert_metrics(
            snapshot["cpu"],
            snapshot["memory"]["percent"],
            snapshot["disk"]["percent"]
        )

    def ask_ai(self):

        question = self.question.text().strip()

        if question == "":
            return

        self.answer.setMarkdown("# ⏳ Analyzing your system...\nPlease wait.")

        snapshot = self.monitor.get_system_snapshot()

        processes = self.process_monitor.get_top_processes()

        response = self.ai.ask(
            snapshot,
            processes,
            question
        )

        self.answer.setMarkdown(response)