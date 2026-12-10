from scipy.io import wavfile
import numpy as np
from utils.instrument_recognizer import *

NOTE_DURATION = 0.75  # seconds per note

# the notes of the melody in order, and the instrument that plays each one
MELODY = [
    ("sounds/melody_notes/piano_D4.wav", "piano"),
    ("sounds/melody_notes/violin_F4.wav", "violin"),
    ("sounds/melody_notes/flute_G4.wav", "flute"),
    ("sounds/melody_notes/trumpet_D4.wav", "trumpet"),
]

REFERENCES = {
    "sounds/instruments/piano/C4.wav": "piano",
    "sounds/instruments/piano/A4.wav": "piano",
    "sounds/instruments/violin/C4.wav": "violin",
    "sounds/instruments/violin/A4.wav": "violin",
    "sounds/instruments/flute/C4.wav": "flute",
    "sounds/instruments/flute/A4.wav": "flute",
    "sounds/instruments/trumpet/C4.wav": "trumpet",
    "sounds/instruments/trumpet/A4.wav": "trumpet",
}


def make_melody(path, fs=44100):
    n = int(NOTE_DURATION * fs)
    fade = int(0.01 * fs)
    melody = []

    for note_path, instrument in MELODY:
        note, _ = load(note_path)
        note = np.pad(note, (0, max(0, n - len(note))))[:n]  
        note = note / np.max(np.abs(note)) * 0.8  
        melody.append(note)

    melody = np.concatenate(melody)
    wavfile.write(path, fs, melody.astype(np.float32))  # float in [-1, 1] like the other mixer tracks


def check_melody(path):
    reference_features = []
    for reference_path in REFERENCES:
        reference_features.append(features(*load(reference_path)))
    reference_labels = list(REFERENCES.values())

    sig, fs = load(path)
    n = int(NOTE_DURATION * fs)

    for i in range(len(MELODY)):
        note = sig[i * n:(i + 1) * n]
        guess = classify(features(note, fs), reference_features, reference_labels)
        print(f"note {i + 1}: {MELODY[i][1]} -> {guess}")


if __name__ == "__main__":
    make_melody("sounds/instrument_melody.wav")
    check_melody("sounds/instrument_melody.wav")
