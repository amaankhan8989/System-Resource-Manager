"""
AI Assistant Module

Uses Ollama's HTTP API to analyze system resources
and provide intelligent suggestions.
"""

import requests


class AIAssistant:

    def __init__(self):
        self.url = "http://localhost:11434/api/generate"
        self.model = "qwen2.5:3b"

    def ask(self, snapshot, processes, question):

        process_info = ""

        for process in processes[:5]:
            process_info += (
                f"- {process['name']} | "
                f"CPU: {process['cpu']}% | "
                f"RAM: {process['memory']}%\n"
            )

        prompt = f"""
You are an expert Windows Performance Analyst.

Analyze ONLY the information provided below.

Current System Status

CPU Usage: {snapshot['cpu']}%
RAM Usage: {snapshot['memory']['percent']}%
Disk Usage: {snapshot['disk']['percent']}%

Top Running Processes

{process_info}

User Question:
{question}

Instructions:

- Answer ONLY using Markdown.
- Keep the response under 120 words.
- Do NOT reveal your thinking process.
- Do NOT use placeholders like "Cause 1".
- Mention actual process names when relevant.
- Give practical advice.

Use EXACTLY this structure:

# 🖥 System Analysis Report

## 📊 Overall Health

Give a health score out of 100 and choose one:
🟢 Healthy
🟡 Moderate Load
🔴 High Load

---

## 🔍 Analysis

Explain what is happening in 2-3 short sentences.

---

## ⚠️ Top Resource Consumers

List the important processes.

---

## 💡 Recommendations

Give exactly three practical recommendations.

---

## ✅ Conclusion

Give one short concluding sentence.
"""

        try:

            response = requests.post(
                self.url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False
                },
                timeout=120
            )

            response.raise_for_status()

            return response.json()["response"].strip()

        except requests.exceptions.ConnectionError:
            return "❌ Unable to connect to Ollama."

        except requests.exceptions.Timeout:
            return "❌ AI response timed out."

        except Exception as e:
            return str(e)