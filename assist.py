from openai import OpenAI
import time
from pygame import mixer
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize the client and mixer
client = OpenAI(
    api_key=os.getenv('OPENAI_API_KEY'),
    default_headers={"OpenAI-Beta": "assistants=v2"}
)
mixer.init()

# Get assistant and thread IDs from environment variables
assistant_id = os.getenv('ASSISTANT_ID', '')
thread_id = os.getenv('THREAD_ID', '')

# Retrieve the assistant and thread if IDs are provided
if assistant_id:
    assistant = client.beta.assistants.retrieve(assistant_id)
else:
    print("WARNING: ASSISTANT_ID not set. Please create an assistant at https://platform.openai.com/assistants")

if thread_id:
    thread = client.beta.threads.retrieve(thread_id)
else:
    # Create a new thread if none exists
    thread = client.beta.threads.create()
    thread_id = thread.id
    print(f"Created new thread: {thread_id}")
    print("Add this to your .env file: THREAD_ID=" + thread_id)

def ask_question_memory(question):
    """Send a question to the OpenAI Assistant and get a response"""
    global thread
    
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
        
        # Wait for completion
        while (run_status := client.beta.threads.runs.retrieve(
            thread_id=thread.id,
            run_id=run.id
        )).status != 'completed':
            if run_status.status == 'failed':
                return "The run failed."
            time.sleep(1)
        
        # Get the response
        messages = client.beta.threads.messages.list(thread_id=thread.id)
        return messages.data[0].content[0].text.value
    
    except Exception as e:
        return f"Error: {str(e)}"

def generate_tts(sentence, speech_file_path):
    """Generate speech from text using OpenAI TTS"""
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
    mixer.music.load(file_path)
    mixer.music.play()

def TTS(text):
    """Convert text to speech and play it"""
    try:
        speech_file_path = generate_tts(text, "speech.mp3")
        if speech_file_path:
            play_sound(speech_file_path)
            while mixer.music.get_busy():
                time.sleep(1)
            mixer.music.unload()
            os.remove(speech_file_path)
        return "done"
    except Exception as e:
        print(f"TTS playback error: {e}")
        return "error"
