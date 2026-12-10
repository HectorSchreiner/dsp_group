from scipy.io import wavfile
import numpy as np


def load(path):
    fs, sig = wavfile.read(path)
    if sig.ndim > 1: # not sure if mono
        sig = sig[:, 0] # i think 0 is the left one... we only need one channel

    return sig.astype(float), fs


def estimate_pitch(sig, fs):
    """
        pitch = 1 / period, the period is the lag where the signal matches a shifted copy of itself best
    """
    sig = sig - np.mean(sig)
    spectrum = np.fft.rfft(sig, 2 * len(sig))

    # auto correlate
    r = np.fft.irfft(np.abs(spectrum) ** 2)[:len(sig)]
    start = np.argmax(r < 0)

    # first peak that is almost the highest
    lag = start + np.argmax(r[start:] > 0.9 * np.max(r[start:]))
    lag = lag + np.argmax(r[lag:lag + lag // 4])  # the top of that peak

    return fs / lag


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

    # brightness: the centre of mass of the spectrum, in multiples of the pitch
    brightness = np.sum(freqs * magnitude) / np.sum(magnitude) / pitch

    # attack: time for the loudness (10 ms moving average) to rise from 10 % to 90 %
    envelope = np.convolve(np.abs(sig), np.ones(441) / 441, mode="same")
    envelope = envelope / np.max(envelope)
    attack = (np.argmax(envelope > 0.9) - np.argmax(envelope > 0.1)) / fs

    feature = [brightness, attack]
    for value in harmonics_db:
        feature.append(value)

    return feature


def classify(feature, reference_features, reference_labels):
    """
        nearest neighbour, each feature divided by its spread so they count equally
    """
    spread = np.std(np.array(reference_features), axis=0)
    distances = []

    for reference in reference_features:
        difference = (np.array(reference) - np.array(feature)) / spread
        distances.append(np.sqrt(np.sum(difference ** 2)))

    return reference_labels[np.argmin(distances)]
