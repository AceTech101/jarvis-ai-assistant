from openai import OpenAI
import time
from pygame import mixer
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize the client
api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    print("ERROR: OPENAI_API_KEY not set in environment variables.")
    print("Please add your OpenAI API key to your .env file.")
    exit(1)

client = OpenAI(
    api_key=api_key,
    default_headers={"OpenAI-Beta": "assistants=v2"}
)

# Initialize pygame mixer
try:
    mixer.init()
except Exception as e:
    print(f"Warning: Could not initialize audio mixer: {e}")
    print("Text-to-speech playback may not work.")

# Get assistant and thread IDs from environment variables
assistant_id = os.getenv('ASSISTANT_ID', '')
thread_id = os.getenv('THREAD_ID', '')

# Assistant and thread objects
assistant = None
thread = None

# Retrieve or create the assistant
if assistant_id:
    try:
        assistant = client.beta.assistants.retrieve(assistant_id)
        print(f"Connected to assistant: {assistant.name or assistant_id}")
    except Exception as e:
        print(f"ERROR: Could not retrieve assistant: {e}")
        print("Please check your ASSISTANT_ID in .env file.")
        exit(1)
else:
    print("WARNING: ASSISTANT_ID not set.")
    print("Please create an assistant at https://platform.openai.com/assistants")
    print("Then add ASSISTANT_ID=your_assistant_id to your .env file.")
    exit(1)

# Retrieve or create the thread
if thread_id:
    try:
        thread = client.beta.threads.retrieve(thread_id)
        print(f"Using existing thread: {thread_id}")
    except Exception as e:
        print(f"Warning: Could not retrieve thread {thread_id}: {e}")
        print("Creating a new thread...")
        thread = client.beta.threads.create()
        print(f"Created new thread: {thread.id}")
        print(f"Add this to your .env file: THREAD_ID={thread.id}")
else:
    # Create a new thread if none exists
    thread = client.beta.threads.create()
    print(f"Created new thread: {thread.id}")
    print(f"Add this to your .env file: THREAD_ID={thread.id}")


def ask_question_memory(question):
    """Send a question to the OpenAI Assistant and get a response"""
    global thread

    if not question or not question.strip():
        return "I didn't catch that. Could you please repeat?"

    try:
        # Create a message in the thread
        client.beta.threads.messages.create(
            thread.id,
            role="user",
            content=question
        )

        # Run the assistant
        run = client.beta.threads.runs.create(
            thread_id=thread.id,
            assistant_id=assistant.id
        )

        # Wait for completion with timeout
        timeout = 60  # 60 seconds timeout
        start_time = time.time()

        while True:
            run_status = client.beta.threads.runs.retrieve(
                thread_id=thread.id,
                run_id=run.id
            )

            if run_status.status == 'completed':
                break
            elif run_status.status == 'failed':
                return "I'm sorry, I encountered an error processing your request."
            elif run_status.status in ['cancelled', 'expired']:
                return "The request was cancelled or expired. Please try again."
            elif run_status.status == 'requires_action':
                return "I need additional input to complete this request."

            # Check timeout
            if time.time() - start_time > timeout:
                return "The request took too long. Please try again."

            time.sleep(1)

        # Get the response
        messages = client.beta.threads.messages.list(thread_id=thread.id)

        if messages.data and messages.data[0].content:
            return messages.data[0].content[0].text.value
        else:
            return "I received an empty response. Please try again."

    except Exception as e:
        print(f"Assistant error: {e}")
        return f"I encountered an error: {str(e)}"


def generate_tts(sentence, speech_file_path):
    """Generate speech from text using OpenAI TTS"""
    if not sentence or not sentence.strip():
        return None

    # OpenAI TTS has a 4096 character limit
    if len(sentence) > 4096:
        sentence = sentence[:4093] + "..."

    try:
        response = client.audio.speech.create(
            model="tts-1",
            voice="echo",
            input=sentence
        )
        response.stream_to_file(speech_file_path)
        return str(speech_file_path)
    except Exception as e:
        print(f"TTS Error: {e}")
        return None


def play_sound(file_path):
    """Play an audio file"""
    if not os.path.exists(file_path):
        print(f"Audio file not found: {file_path}")
        return False

    try:
        mixer.music.load(file_path)
        mixer.music.play()
        return True
    except Exception as e:
        print(f"Error playing audio: {e}")
        return False


def TTS(text):
    """Convert text to speech and play it"""
    if not text or not text.strip():
        return "skipped"

    try:
        speech_file_path = "speech.mp3"
        result = generate_tts(text, speech_file_path)

        if result and os.path.exists(speech_file_path):
            if play_sound(speech_file_path):
                # Wait for audio to finish playing
                while mixer.music.get_busy():
                    time.sleep(0.1)
                mixer.music.unload()

            # Clean up the audio file
            try:
                os.remove(speech_file_path)
            except Exception:
                pass

            return "done"
        else:
            return "tts_failed"

    except Exception as e:
        print(f"TTS playback error: {e}")
        return "error"
