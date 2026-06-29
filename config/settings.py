"""
Application configuration settings.

Author: Amaan Khan
Project: AI System Resource Monitor
"""

# ----------------------------
# Application
# ----------------------------

APP_NAME = "AI System Resource Monitor"
APP_VERSION = "1.0.0"

# ----------------------------
# Monitoring
# ----------------------------

REFRESH_RATE = 1  # seconds

# ----------------------------
# Database
# ----------------------------

DATABASE_NAME = "data/system_monitor.db"

# ----------------------------
# AI
# ----------------------------

OLLAMA_MODEL = "qwen3:4b"

# ----------------------------
# Alerts
# ----------------------------

CPU_ALERT = 90
RAM_ALERT = 90
DISK_ALERT = 90

# ----------------------------
# Health Score
# ----------------------------

MAX_HEALTH_SCORE = 100