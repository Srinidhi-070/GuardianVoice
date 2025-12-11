# src/audio_listener.py
import os
import uuid
import sounddevice as sd
import soundfile as sf

def record_chunk(duration=15, fs=16000, out_dir="tmp_audio"):
    """
    Record `duration` seconds from default microphone, save as wav, return filepath.
    """
    os.makedirs(out_dir, exist_ok=True)
    filename = os.path.join(out_dir, f"{uuid.uuid4().hex}.wav")
    print(f"[AUDIO] Recording for {duration}s — speak now...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='float32')
    sd.wait()
    # soundfile expects a 2D array (samples, channels) for WAV; our recording shape is (samples, 1)
    sf.write(filename, recording, fs)
    print(f"[AUDIO] Saved: {filename}")
    return filename

if __name__ == "__main__":
    # quick manual test when running this file directly
    p = record_chunk(duration=4)
    print("Recorded file:", p)
