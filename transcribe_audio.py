import whisper
import os
import platform

base_dir = os.path.dirname(__file__)

if platform.system() == "Windows":
    ffmpeg_path = os.path.join(base_dir, "ffmpeg.exe")
else:
    ffmpeg_path = os.path.join(base_dir, "ffmpeg")

if os.path.exists(ffmpeg_path):
    os.environ["PATH"] = base_dir + os.pathsep + os.environ["PATH"]

def transcribe_audio_to_text(audio_file):
    """Transcribe audio using Whisper."""
    model = whisper.load_model("base")
    print("\nLoaded model, now transcribing...")
    result = model.transcribe(audio_file)
    print("\nTranscription complete!")
    return result['text']

def audio_transcribe(audio_files):
    """Process audio files and transcribe them."""
    output_folder = "transcriptions"
    os.makedirs(output_folder, exist_ok=True)

    results = []

    for i, audio_file in enumerate(audio_files):
        print(f"Processing Audio File {i+1}: {audio_file}")
        transcription = transcribe_audio_to_text(audio_file)

        output_file = os.path.join(output_folder, f"transcription_{i+1}.txt")
        with open(output_file, 'w') as f:
            f.write(transcription)

        print(f"Transcription saved to {output_file}\n")
        results.append((audio_file, output_file))

    return results


# Only run manually if executed directly
if __name__ == "__main__":
    audio_files = ["downloads/test_audio.m4a"]
    audio_transcribe(audio_files)

