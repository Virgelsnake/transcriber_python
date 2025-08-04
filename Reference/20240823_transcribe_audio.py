import whisper
import os

# Get the absolute path to the directory of the current script
script_dir = os.path.dirname(os.path.abspath(__file__))

# Define the absolute path to the audio file
audio_path = os.path.join(script_dir, "Greggs.mp3")

# Check if the file exists
if not os.path.exists(audio_path):
    print(f"Error: Audio file not found at {audio_path}")
else:
    try:
        # Load the whisper model
        # You can choose other models like "tiny", "small", "medium", "large"
        model = whisper.load_model("base")

        # Transcribe the audio file, explicitly setting the language
        print("Transcribing audio... This may take a moment.")
        result = model.transcribe(audio_path, language='en')

        # Print the transcribed text
        print("\nTranscription:")
        print(result["text"])
    except Exception as e:
        print(f"An error occurred during transcription: {e}")
