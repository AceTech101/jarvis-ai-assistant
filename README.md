# Jarvis AI Assistant

A conversational AI voice assistant powered by OpenAI Whisper, GPT-3.5, and TTS - similar to Jarvis from Iron Man.

## Features

- 🎤 Real-Time Speech Recognition using Whisper V3
- 🧠 Intelligent conversation with GPT-3.5 Turbo
- 🔊 Natural voice output with OpenAI TTS
- 🎯 Customizable hotword activation (e.g., "Hey Jarvis")
- ⚡ Fast response times
- 🛠️ Extensible with custom commands

## Prerequisites

- Python 3.9 or higher
- Microphone configured as default recording device
- OpenAI API key with access to:
  - Whisper API
  - GPT-3.5 Turbo API
  - TTS API
  - Assistants API

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/AceTech101/jarvis-ai-assistant.git
cd jarvis-ai-assistant
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up OpenAI API

1. Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
2. Set it as an environment variable:

**Windows:**
```bash
set OPENAI_API_KEY=your-api-key-here
```

**Mac/Linux:**
```bash
export OPENAI_API_KEY=your-api-key-here
```

3. Create an OpenAI Assistant:
   - Go to [OpenAI Assistants](https://platform.openai.com/assistants)
   - Create a new assistant
   - Save your Assistant ID and Thread ID

### 4. Configure the Assistant

Update the `assist.py` file with your:
- Assistant ID
- Thread ID (optional, can be created dynamically)

## Usage

### Running the Assistant

```bash
python jarvis.py
```

### Using Voice Commands

1. Wait for "Say something..." message
2. Say the hotword: **"Hey Jarvis"** or **"Jarvis"**
3. Speak your command or question
4. Wait for Jarvis to respond

### Command Line Options

Customize the assistant behavior with these options:

```bash
python jarvis.py --model base --energy_threshold 300
```

**Available options:**
- `--model`: Whisper model size (tiny, base, small, medium, large) - default: tiny
- `--non_english`: Use non-English model
- `--energy_threshold`: Microphone sensitivity for speech detection
- `--record_timeout`: Real-time recording duration in seconds
- `--phrase_timeout`: Silence duration to detect end of phrase

## Project Structure

```
jarvis-ai-assistant/
├── jarvis.py          # Main entry point
├── assist.py          # OpenAI Assistant integration
├── assist_local.py    # Local LLM version (optional)
├── tools.py           # Custom command tools
├── spot.py            # Spotify integration (optional)
├── requirements.txt   # Python dependencies
├── .gitignore        # Git ignore file
├── LICENSE           # MIT License
└── README.md         # This file
```

## Customization

### Adding Custom Hotwords

Edit `jarvis.py` and modify the `hot_words` list:

```python
hot_words = ["jarvis", "hey jarvis", "computer"]
```

### Adjusting Microphone Sensitivity

Tune these parameters in `jarvis.py`:

```python
energy_threshold = 300  # Lower = more sensitive
record_timeout = 2      # Recording duration
phrase_timeout = 0.5    # Silence detection
```

## Troubleshooting

### Common Issues

**"No module named 'RealtimeSTT'"**
- Install: `pip install RealtimeSTT`

**"Invalid API Key"**
- Make sure your OpenAI API key is set correctly
- Check that it has access to all required APIs

**"Microphone not working"**
- Set your microphone as the default recording device
- Check microphone permissions in system settings
- Try adjusting `energy_threshold`

**"Assistant doesn't respond"**
- Verify your Assistant ID and Thread ID are correct
- Check OpenAI API status
- Ensure you have sufficient API credits

## Development Setup in VSCode

### 1. Open Project in VSCode

```bash
code .
```

### 2. Install Python Extension

- Open Extensions (Ctrl+Shift+X)
- Search for "Python"
- Install the Microsoft Python extension

### 3. Select Python Interpreter

- Press `Ctrl+Shift+P`
- Type "Python: Select Interpreter"
- Choose your Python 3.9+ installation

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```
OPENAI_API_KEY=your-api-key-here
ASSISTANT_ID=your-assistant-id
THREAD_ID=your-thread-id
```

### 5. Run and Debug

- Open `jarvis.py`
- Press `F5` to start debugging
- Or use terminal: `python jarvis.py`

## Future Enhancements

- [ ] Add weather integration
- [ ] Spotify music control
- [ ] Calendar management
- [ ] Smart home integration
- [ ] Local LLM support (Ollama)
- [ ] Web search capabilities
- [ ] Multi-language support

## Credits

Inspired by [Concept Bytes' Jarvis Tutorial](https://www.patreon.com/cw/ConceptBytes) and the Jarvis AI from Marvel's Iron Man.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions:
- Open an issue on GitHub
- Check the [discussions](https://github.com/AceTech101/jarvis-ai-assistant/discussions)

---

Built with ❤️ by [AceTech101](https://github.com/AceTech101)
