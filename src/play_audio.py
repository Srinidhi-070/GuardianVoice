# src/play_audio.py
import soundfile as sf
import sounddevice as sd
import sys

def play_file(path):
    data, fs = sf.read(path)
    print(f"[PLAY] Playing {path} at {fs} Hz, shape={data.shape}")
    sd.play(data, fs)
    sd.wait()
    print("[PLAY] Done.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python play_audio.py <path_to_wav>")
    else:
        play_file(sys.argv[1])
