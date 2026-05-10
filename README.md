# 🤖 Jarvis AI Assistant

> A real-time AI voice assistant built with Python — powered by OpenAI Whisper, GPT-3.5 Turbo, and Text-to-Speech. Inspired by the Jarvis AI from Iron Man.

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat&logo=python&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5-412991?style=flat&logo=openai&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat)

---

## 📌 Overview

Jarvis AI Assistant is a fully voice-driven personal assistant that listens for a hotword ("Jarvis"), processes your speech using OpenAI Whisper, sends it to a GPT-3.5 Turbo powered assistant with persistent memory, and speaks the response back to you using OpenAI's TTS (Text-to-Speech) engine.

It works in a continuous loop — always listening, responding naturally, and even executing system commands like weather lookups, music control, and web search.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎤 **Hotword Activation** | Listens continuously and activates only when you say "Jarvis" |
| 🗣️ **Real-Time Speech-to-Text** | Uses `RealtimeSTT` with OpenAI Whisper (`tiny.en` model) for fast transcription |
| 🧠 **Persistent Conversation Memory** | Uses OpenAI Assistants API with thread-based memory — Jarvis remembers your conversation |
| 🔊 **Natural Voice Responses** | Converts AI responses to speech using OpenAI TTS (`tts-1`, voice: `echo`) |
| ⚡ **Auto Follow-Up** | If Jarvis asks you a question, it skips the hotword and listens immediately for your reply |
| 🛠️ **Command Execution** | Supports custom commands (weather, search, music play/pause/skip) via `tools.py` |
| 📅 **Timestamp Awareness** | Automatically appends the current date/time to every query so Jarvis is time-aware |

---

## 📁 Project Structure

```
jarvis-ai-assistant/
├── jarvis.py          # Main loop — hotword detection, recording, orchestration
├── assist.py          # OpenAI Assistant + TTS integration
├── tools.py           # Command parser (weather, search, music control)
├── requirements.txt   # Python dependencies
├── .env.example       # Example environment variable config
└── README.md
```

### File Breakdown

**`jarvis.py` — The Main Brain**
The entry point that runs the core loop:
1. Starts a `RealtimeSTT` audio recorder listening to your microphone
2. Detects the hotword `"jarvis"` in transcribed text
3. Stops recording, sends text + current timestamp to `assist.py`
4. Plays the AI's spoken response via TTS
5. If the response contains a `#command`, passes it to `tools.py`
6. If the response ends in a question `?`, skips the hotword check so you can reply naturally

**`assist.py` — The AI Core**
Handles all OpenAI API interactions:
- Connects to the OpenAI Assistants API (v2) using your `ASSISTANT_ID`
- Creates or retrieves a persistent **thread** for conversation memory
- Sends user messages and polls the thread until the run completes
- Generates TTS audio using `tts-1` model with the `echo` voice
- Plays audio back using `pygame.mixer` and deletes the temp file after playback

**`tools.py` — Command Execution**
Parses commands embedded in AI responses (formatted as `response text#command`):
- `weather` — Hook for weather API integration
- `search` — Hook for web/image search
- `play` / `pause` / `skip` / `previous` — Hooks for music playback control
- Fully extensible — add your own commands by adding `elif` blocks

---

## 🛠️ Prerequisites

Before running Jarvis, make sure you have:

- **Python 3.9 or higher**
- **A working microphone** set as your default recording device
- **An OpenAI API key** with access to:
  - `whisper-1` (Speech-to-Text)
  - `gpt-3.5-turbo` (Language Model)
  - `tts-1` (Text-to-Speech)
  - `assistants` API (v2)
- **An OpenAI Assistant** created at [platform.openai.com/assistants](https://platform.openai.com/assistants)

---

## 🚀 Installation

**1. Clone the repository**
```bash
git clone https://github.com/AceTech101/jarvis-ai-assistant.git
cd jarvis-ai-assistant
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Set up your environment variables**

Copy the example env file and fill in your values:
```bash
cp .env.example .env
```

Then edit `.env`:
```env
# Required
OPENAI_API_KEY=your-openai-api-key-here
ASSISTANT_ID=your-assistant-id-here

# Optional (auto-created if left blank)
THREAD_ID=your-thread-id-here

# Optional overrides
WHISPER_MODEL=tiny.en
GPT_MODEL=gpt-3.5-turbo
ENERGY_THRESHOLD=300
RECORD_TIMEOUT=2
PHRASE_TIMEOUT=0.5
```

> ⚠️ If `THREAD_ID` is left blank, Jarvis will automatically create a new conversation thread and print the ID — save it in your `.env` to preserve memory across sessions.

---

## ▶️ Usage

```bash
python jarvis.py
```

Once running:
1. You'll see `Say something...` in the terminal
2. Say **"Jarvis"** followed by your command or question
3. Jarvis will transcribe your speech, think, and respond out loud
4. If Jarvis asks you a follow-up question, just reply — no need to say "Jarvis" again

**Example interactions:**
```
You:    "Jarvis, what's the weather like today?"
Jarvis: "The weather command has been detected. I'll pull that up for you."

You:    "Jarvis, tell me a joke."
Jarvis: "Why don't scientists trust atoms? Because they make up everything!"

You:    "Jarvis, play some music."
Jarvis: "Playing music now." [triggers play command in tools.py]
```

---

## ⚙️ How It Works (Under the Hood)

```
[Microphone]
     ↓
[RealtimeSTT] — Whisper tiny.en — transcribes speech to text
     ↓
[Hotword Check] — is "jarvis" in the text?
     ↓
[assist.ask_question_memory()] — sends text + timestamp to OpenAI Assistant
     ↓
[OpenAI Assistant Thread] — GPT-3.5 generates a response with memory
     ↓
[Response parsed] — splits on '#' — text goes to TTS, command goes to tools.py
     ↓
[OpenAI TTS] — converts response text to speech audio (echo voice)
     ↓
[pygame.mixer] — plays audio back through your speakers
     ↓
[Loop continues] — listening again
```

---

## 🛠️ Extending Jarvis

You can add your own commands in `tools.py`:

```python
elif "lights" in command:
    # TODO: Connect to smart home API
    print("Toggling lights...")

elif "reminder" in command:
    # TODO: Set a reminder or alarm
    print("Setting reminder...")
```

You can also update your **OpenAI Assistant's system prompt** at [platform.openai.com/assistants](https://platform.openai.com/assistants) to give Jarvis a custom personality, knowledge base, or specific behaviors.

---

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `openai` | GPT-3.5, Whisper, TTS, Assistants API |
| `RealtimeSTT` | Real-time microphone transcription |
| `pygame` | Audio playback for TTS responses |
| `python-dotenv` | Loads environment variables from `.env` |

Install all at once:
```bash
pip install -r requirements.txt
```

---

## 📝 Environment Variables Reference

| Variable | Required | Description |
|---|---|---|
| `OPENAI_API_KEY` | Yes | Your OpenAI API key |
| `ASSISTANT_ID` | Yes | ID of your OpenAI Assistant |
| `THREAD_ID` | No | Existing thread ID for persistent memory |
| `WHISPER_MODEL` | No | Whisper model to use (default: `tiny.en`) |
| `GPT_MODEL` | No | GPT model override (default: `gpt-3.5-turbo`) |
| `ENERGY_THRESHOLD` | No | Microphone sensitivity (default: `300`) |
| `RECORD_TIMEOUT` | No | Max seconds of silence before cutting off (default: `2`) |
| `PHRASE_TIMEOUT` | No | Phrase detection timeout (default: `0.5`) |

---

## 🚧 Known Limitations & Roadmap

- [ ] Weather API integration (hook exists in `tools.py`)
- [ ] Web search integration
- [ ] Spotify / music playback integration
- [ ] GUI or system tray interface
- [ ] Multi-language support
- [ ] Wake word customization via config file

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Joshua Jupiter** — [@AceTech101](https://github.com/AceTech101)

> Built with ❤️ from Barbados 🇧🇧 | [CodedByJosh](https://codedbyjosh.com)
