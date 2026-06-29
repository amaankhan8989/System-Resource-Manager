# 🤖 AI System Resource Monitor

An AI-powered desktop application built using **Python** and **PyQt6** that monitors system resources in real-time, logs historical data using **SQLite**, visualizes resource utilization through graphs, and provides intelligent performance analysis using a **Local Large Language Model (LLM)** powered by **Ollama**.

---

## 📌 Features

* 📊 Real-time CPU Usage Monitoring
* 💾 Real-time RAM Usage Monitoring
* 💿 Disk Usage Monitoring
* 🌐 Network Usage Monitoring
* 📋 Top Running Processes
* 🗄️ Historical Resource Logging using SQLite
* 📈 Resource Utilization Graphs
* 🤖 AI-powered System Performance Analysis
* 💻 Modern GUI built with PyQt6

---

## 🛠️ Technologies Used

* Python 3.13
* PyQt6
* psutil
* SQLite3
* Matplotlib
* Requests
* Ollama
* Qwen2.5:3B LLM

---

## 📂 Project Structure

```
SysMonitor/
│
├── ai/
│   └── ai_assistant.py
│
├── config/
│   └── settings.py
│
├── data/
│   └── system_monitor.db
│
├── database/
│   └── database.py
│
├── graphs/
│   └── graph.py
│
├── monitor/
│   ├── process_monitor.py
│   └── system_monitor.py
│
├── ui/
│   └── dashboard.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/SysMonitor.git
```

Navigate into the project

```bash
cd SysMonitor
```

Install dependencies

```bash
pip install -r requirements.txt
```

Install Ollama

https://ollama.com/

Download the model

```bash
ollama pull qwen2.5:3b
```

Run Ollama

```bash
ollama serve
```

Run the application

```bash
python main.py
```

---

## 🤖 AI Features

The application integrates a locally running Large Language Model (LLM) through Ollama.

The AI can:

* Analyze current CPU, RAM and Disk usage
* Identify resource-intensive processes
* Explain possible causes of high resource utilization
* Suggest practical optimization techniques
* Provide an overall system health assessment

No internet connection is required for AI analysis after downloading the model.

---

## 📈 Historical Logging

The application automatically stores system metrics in a SQLite database every few seconds.

Logged data includes:

* Timestamp
* CPU Usage
* RAM Usage
* Disk Usage

This data is later used to generate historical utilization graphs.

---

## 📷 Screenshots

Add screenshots of:

* Dashboard
* AI Analysis
* Resource Graph

---

## 🚀 Future Improvements

* Live updating graphs
* Export reports as PDF
* Dark Mode
* Multi-platform support
* Email alerts for high resource usage
* AI chat history
* Predictive resource analysis using Machine Learning

---

## 👨‍💻 Author

Amaan Khan

RGPV University

---

## 📜 License

This project is developed for educational purposes.
