# 🤖 Friday AI Voice Assistant

Friday is a Python-based **AI-Powered Voice Assistant** that listens for the wake word **"Friday"** and can perform tasks like opening websites, playing music, fetching news, and answering queries using OpenAI’s GPT.

---

## ✨ Features
- 🎤 **Voice Recognition** → Listens for commands starting with "Friday".
- 🌐 **Web Browsing** → Opens Google, YouTube, LinkedIn, and more.
- 🎵 **Music Playback** → Plays songs from a customizable library with fuzzy matching.
- 📰 **News Headlines** → Fetches live news using the News API.
- 🤖 **AI Conversations** → Answers queries via OpenAI GPT.
- 🔊 **Text-to-Speech** → Responds with natural speech (pyttsx3).

---

## 🛠️ Tech Stack
- **Python 3.11+**
- `speechrecognition`, `pyttsx3`, `fuzzywuzzy`
- `requests` (News API)
- `openai` (GPT responses)
- **APIs** → News API, OpenAI API

---

## ⚙️ Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/vathsa-23/Friday-AI-Voice-Assistant.git
   cd Friday-AI-Voice-Assistant

2.Install dependencies:
   pip install -r requirements.txt

3.🔑 API Keys Setup
   You need two API keys:
   NEWS_API_KEY → from NewsAPI.org
   OPENAI_API_KEY → from OpenAI
   
   **Security Note
   This project is configured to read keys from your system environment variables.**
   
   On Windows (PowerShell):
   setx NEWS_API_KEY "your_key_here"
   setx OPENAI_API_KEY "your_key_here"
   ⚠️ Restart your terminal after setting.
   ⚠️ You could hardcode keys in code, but this is risky and not recommended.

▶️ Usage
   Run the assistant:
   python src/main.py
   Speak commands starting with "Friday".
   Examples:
   Friday open YouTube
   Friday play Shape of You
   Friday news
   Friday who is Elon Musk?