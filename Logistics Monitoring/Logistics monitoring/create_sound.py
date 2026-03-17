import wave
import struct
import math

def generate_beep(filename="alert.wav", duration=0.5, freq=440.0, volume=0.5):
    sample_rate = 44100
    n_samples = int(duration * sample_rate)
    
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        
        for i in range(n_samples):
            value = int(volume * 32767.0 * math.sin(2.0 * math.pi * freq * i / sample_rate))
            data = struct.pack('<h', value)
            wav_file.writeframesraw(data)

if __name__ == "__main__":
    # Generate two beeps for a siren effect
    generate_beep("alert.wav", duration=0.6, freq=800, volume=0.7)
    print("alert.wav created.")
