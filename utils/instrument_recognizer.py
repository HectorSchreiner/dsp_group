from scipy.io import wavfile
import numpy as np

NOTE_NAMES = ["A", "A#", "B", "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#"]

def load(path):
    fs, sig = wavfile.read(path)

    return sig.astype(float), fs


# pitch = 1 / period, the period is the lag where the signal matches a shifted copy of itself best
def estimate_pitch(sig, fs):
    spectrum = np.fft.rfft(sig, 2 * len(sig))
    r = np.fft.irfft(np.abs(spectrum) ** 2)[:len(sig)]  # autocorrelation
    start = np.argmax(r < 0)  # skip the peak at lag 0
    lag = start + np.argmax(r[start:] > 0.9 * np.max(r[start:]))  # first peak that is almost the highest
    lag = lag + np.argmax(r[lag:lag + lag // 4])  # the top of that peak

    return fs / lag


def nearest_note(pitch):
    semitones = round(12 * np.log2(pitch / 440))
    cents = 1200 * np.log2(pitch / 440) - 100 * semitones

    return NOTE_NAMES[semitones % 12], cents


def features(sig, fs):
    pitch = estimate_pitch(sig, fs)
    magnitude = np.abs(np.fft.rfft(sig * np.hanning(len(sig))))
    freqs = np.fft.rfftfreq(len(sig), 1 / fs)

    # the strongest peak near each multiple of the pitch (harmonic 1 to 6)
    harmonics = []
    for k in range(1, 7):
        near_harmonic = np.abs(freqs - k * pitch) < 0.03 * k * pitch
        harmonics.append(np.max(magnitude[near_harmonic]))

    # harmonics 2 to 6 in dB relative to the fundamental
    harmonics_db = []
    for k in range(1, 6):
        harmonics_db.append(20 * np.log10(harmonics[k] / harmonics[0]))

    brightness = np.sum(freqs * magnitude) / np.sum(magnitude) / pitch

     # 10 ms moving average
    envelope = np.convolve(np.abs(sig), np.ones(441) / 441, mode="same")  
    envelope = envelope / np.max(envelope)
    attack = (np.argmax(envelope > 0.9) - np.argmax(envelope > 0.1)) / fs

    feature = [brightness, attack]

    for value in harmonics_db:
        feature.append(value)

    return feature


# nearest neighbour, each feature divided by its spread so they count equally
def classify(feature, reference_features, reference_labels):
    spread = np.std(np.array(reference_features), axis=0)
    distances = []
    for reference in reference_features:
        difference = (np.array(reference) - np.array(feature)) / spread
        distances.append(np.sqrt(np.sum(difference ** 2)))

    return reference_labels[np.argmin(distances)]
