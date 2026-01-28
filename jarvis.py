from RealtimeSTT import AudioToTextRecorder
import assist
import tools

if __name__ == '__main__':
    try:
        recorder = AudioToTextRecorder(
            spinner=False,
            model="tiny.en",
            language="en",
            post_speech_silence_duration=0.1,
            silero_sensitivity=0.4
        )
    except Exception as e:
        print(f"Error initializing audio recorder: {e}")
        print("Make sure your microphone is connected and working.")
        exit(1)

    hot_words = ["jarvis"]
    skip_hot_word_check = False

    print("Jarvis is ready. Say 'Jarvis' followed by your command...")

    while True:
        try:
            current_text = recorder.text()

            if not current_text:
                continue

            print(f"Heard: {current_text}")

            # Check for hot word or if we're in follow-up mode
            if any(hot_word in current_text.lower() for hot_word in hot_words) or skip_hot_word_check:
                print(f"User: {current_text}")
                recorder.stop()

                # Get response from assistant
                response = assist.ask_question_memory(current_text)
                print(f"Jarvis: {response}")

                # Extract speech part (before any command delimiter)
                speech = response.split('#')[0].strip()

                # Convert response to speech and play it
                assist.TTS(speech)

                # Check if follow-up question mode should be enabled
                skip_hot_word_check = "?" in response

                # Check for and execute any embedded commands
                if '#' in response and len(response.split('#')) > 1:
                    command = response.split('#')[1].strip()
                    tools.parse_command(command)

                recorder.start()

        except KeyboardInterrupt:
            print("\nShutting down Jarvis...")
            break
        except Exception as e:
            print(f"Error: {e}")
            continue
