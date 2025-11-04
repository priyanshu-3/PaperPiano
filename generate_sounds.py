import numpy as np
import wave
import os

def generate_piano_note(frequency, duration=1.0, sample_rate=22050, volume=0.5):
    """
    Generate a piano-like sound using additive synthesis
    
    Args:
        frequency: Fundamental frequency of the note in Hz
        duration: Duration of the note in seconds
        sample_rate: Sample rate in Hz
        volume: Volume level (0.0 to 1.0)
    
    Returns:
        numpy array containing the audio samples
    """
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    
    # Piano sound is created using multiple harmonics with envelope
    # Fundamental + harmonics with decreasing amplitude
    harmonics = [1, 2, 3, 4, 5, 6, 7, 8]
    harmonic_amplitudes = [1.0, 0.5, 0.3, 0.2, 0.15, 0.1, 0.05, 0.03]
    
    note = np.zeros_like(t)
    for harmonic, amplitude in zip(harmonics, harmonic_amplitudes):
        note += amplitude * np.sin(2 * np.pi * frequency * harmonic * t)
    
    # Apply ADSR envelope (Attack, Decay, Sustain, Release)
    attack_time = 0.01  # 10ms
    decay_time = 0.1    # 100ms
    sustain_level = 0.7
    release_time = 0.3  # 300ms
    
    total_samples = len(note)
    attack_samples = int(attack_time * sample_rate)
    decay_samples = int(decay_time * sample_rate)
    release_samples = int(release_time * sample_rate)
    sustain_samples = total_samples - attack_samples - decay_samples - release_samples
    
    envelope = np.zeros(total_samples)
    
    # Attack
    envelope[:attack_samples] = np.linspace(0, 1, attack_samples)
    
    # Decay
    if decay_samples > 0:
        envelope[attack_samples:attack_samples+decay_samples] = np.linspace(1, sustain_level, decay_samples)
    
    # Sustain
    if sustain_samples > 0:
        envelope[attack_samples+decay_samples:attack_samples+decay_samples+sustain_samples] = sustain_level
    
    # Release
    if release_samples > 0:
        envelope[-release_samples:] = np.linspace(sustain_level, 0, release_samples)
    
    # Apply envelope
    note = note * envelope
    
    # Normalize and apply volume
    note = note / np.max(np.abs(note))
    note = note * volume
    
    return note

def save_wav(filename, audio_data, sample_rate=22050):
    """Save audio data as WAV file"""
    # Convert to 16-bit integer
    audio_data = np.int16(audio_data * 32767)
    
    with wave.open(filename, 'w') as wav_file:
        # Set parameters: nchannels, sampwidth, framerate, nframes, comptype, compname
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 2 bytes = 16 bits
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(audio_data.tobytes())

def main():
    """Generate piano notes for one octave (C4 to C5)"""
    
    # Create sounds directory
    sounds_dir = 'sounds'
    if not os.path.exists(sounds_dir):
        os.makedirs(sounds_dir)
        print(f"Created directory: {sounds_dir}")
    
    # Piano note frequencies for one octave (C4 to C5)
    # Using equal temperament tuning
    notes = {
        'C': 261.63,   # C4 (Middle C)
        'D': 293.66,   # D4
        'E': 329.63,   # E4
        'F': 349.23,   # F4
        'G': 392.00,   # G4
        'A': 440.00,   # A4
        'B': 493.88,   # B4
        'C5': 523.25,  # C5
    }
    
    print("Generating piano sounds...")
    print("=" * 50)
    
    sample_rate = 22050
    duration = 1.5  # seconds
    
    for note_name, frequency in notes.items():
        print(f"Generating {note_name} ({frequency:.2f} Hz)...")
        
        # Generate the note
        audio = generate_piano_note(frequency, duration, sample_rate, volume=0.6)
        
        # Save as WAV file
        filename = os.path.join(sounds_dir, f'{note_name}.wav')
        save_wav(filename, audio, sample_rate)
        
        print(f"  ✓ Saved: {filename}")
    
    print("=" * 50)
    print(f"Successfully generated {len(notes)} piano notes!")
    print(f"Files saved in: {sounds_dir}/")
    print("\nYou can now run: python paper_piano.py")

if __name__ == "__main__":
    main()

