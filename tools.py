"""
Command parsing and execution for Jarvis assistant
This module handles special commands that can be triggered by the assistant
"""

import os
import webbrowser
import subprocess
import platform

# Try to import optional dependencies
try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False
    print("Warning: 'requests' not installed. Weather functionality disabled.")

try:
    from pygame import mixer
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False
    print("Warning: 'pygame' not installed. Music control disabled.")


def get_weather(city="London"):
    """
    Get weather information for a city using wttr.in API (no API key required)

    Args:
        city (str): The city name to get weather for

    Returns:
        str: Weather information or error message
    """
    if not REQUESTS_AVAILABLE:
        return "Weather functionality requires 'requests' package. Install with: pip install requests"

    try:
        # Use wttr.in for simple weather (no API key needed)
        url = f"https://wttr.in/{city}?format=3"
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return response.text.strip()
        else:
            return f"Could not get weather for {city}"

    except requests.Timeout:
        return "Weather request timed out. Please try again."
    except requests.RequestException as e:
        return f"Weather error: {str(e)}"


def web_search(query):
    """
    Open a web search in the default browser

    Args:
        query (str): The search query
    """
    if not query:
        print("No search query provided")
        return

    # URL encode the query
    encoded_query = query.replace(' ', '+')
    search_url = f"https://www.google.com/search?q={encoded_query}"

    try:
        webbrowser.open(search_url)
        print(f"Opened search for: {query}")
    except Exception as e:
        print(f"Could not open browser: {e}")


def open_application(app_name):
    """
    Open an application by name

    Args:
        app_name (str): The name of the application to open
    """
    system = platform.system().lower()

    try:
        if system == "darwin":  # macOS
            subprocess.Popen(["open", "-a", app_name])
        elif system == "windows":
            subprocess.Popen(["start", app_name], shell=True)
        else:  # Linux
            subprocess.Popen([app_name])
        print(f"Opening {app_name}")
    except Exception as e:
        print(f"Could not open {app_name}: {e}")


def play_music(query=None):
    """
    Play music - opens Spotify or YouTube Music with a search query

    Args:
        query (str, optional): Song or artist to search for
    """
    if query:
        # Open Spotify search
        encoded_query = query.replace(' ', '%20')
        url = f"https://open.spotify.com/search/{encoded_query}"
    else:
        # Just open Spotify
        url = "https://open.spotify.com"

    try:
        webbrowser.open(url)
        print(f"Opening Spotify{' for: ' + query if query else ''}")
    except Exception as e:
        print(f"Could not open music player: {e}")


def pause_music():
    """Pause currently playing music"""
    if PYGAME_AVAILABLE and mixer.get_init():
        try:
            mixer.music.pause()
            print("Music paused")
        except Exception as e:
            print(f"Could not pause music: {e}")
    else:
        print("No music player initialized")


def resume_music():
    """Resume paused music"""
    if PYGAME_AVAILABLE and mixer.get_init():
        try:
            mixer.music.unpause()
            print("Music resumed")
        except Exception as e:
            print(f"Could not resume music: {e}")
    else:
        print("No music player initialized")


def stop_music():
    """Stop currently playing music"""
    if PYGAME_AVAILABLE and mixer.get_init():
        try:
            mixer.music.stop()
            print("Music stopped")
        except Exception as e:
            print(f"Could not stop music: {e}")
    else:
        print("No music player initialized")


def set_volume(level):
    """
    Set music volume

    Args:
        level (float): Volume level between 0.0 and 1.0
    """
    if PYGAME_AVAILABLE and mixer.get_init():
        try:
            level = max(0.0, min(1.0, float(level)))
            mixer.music.set_volume(level)
            print(f"Volume set to {int(level * 100)}%")
        except Exception as e:
            print(f"Could not set volume: {e}")
    else:
        print("No music player initialized")


def parse_command(command):
    """
    Parse and execute commands from the assistant
    Commands can include weather, search, music control, etc.

    The assistant should format commands as: #command_name-parameter
    For example: #weather-london or #search-python tutorials

    Args:
        command (str): The command string to parse

    Returns:
        str: Result of command execution
    """
    if not command:
        return "No command provided"

    command = command.lower().strip()
    print(f"Executing command: {command}")

    # Parse command and parameters (format: command-parameter)
    parts = command.split('-', 1)
    cmd = parts[0].strip()
    param = parts[1].strip() if len(parts) > 1 else None

    # Weather command
    if "weather" in cmd:
        city = param if param else "London"
        result = get_weather(city)
        print(f"Weather: {result}")
        return result

    # Search command
    elif "search" in cmd:
        if param:
            web_search(param)
            return f"Searching for: {param}"
        else:
            print("No search query provided")
            return "No search query provided"

    # Open application
    elif "open" in cmd:
        if param:
            open_application(param)
            return f"Opening: {param}"
        else:
            print("No application specified")
            return "No application specified"

    # Play music
    elif "play" in cmd:
        play_music(param)
        return f"Playing music{': ' + param if param else ''}"

    # Pause music
    elif "pause" in cmd:
        pause_music()
        return "Music paused"

    # Resume music
    elif "resume" in cmd or "unpause" in cmd:
        resume_music()
        return "Music resumed"

    # Stop music
    elif "stop" in cmd:
        stop_music()
        return "Music stopped"

    # Skip track (opens next in Spotify)
    elif "skip" in cmd or "next" in cmd:
        print("Skip command - opening next track")
        # For Spotify, we can't directly skip, but we can inform user
        return "Skip command received - use Spotify controls to skip"

    # Previous track
    elif "previous" in cmd or "back" in cmd:
        print("Previous track command")
        return "Previous command received - use Spotify controls to go back"

    # Volume control
    elif "volume" in cmd:
        if param:
            try:
                level = float(param) / 100 if float(param) > 1 else float(param)
                set_volume(level)
                return f"Volume set to {int(level * 100)}%"
            except ValueError:
                return "Invalid volume level"
        else:
            return "No volume level specified"

    # Unknown command
    else:
        print(f"Unknown command: {command}")
        return f"Unknown command: {command}"
