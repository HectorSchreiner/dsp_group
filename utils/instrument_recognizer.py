from __future__ import annotations
from scipy.io import wavfile
from dataclasses import dataclass
import numpy as np
from utils.utility import *


SEMITONES_PER_OCTAVE = 12
CENTS_PER_SEMITONE = 100
NOTE_NAMES_FROM_A = ["A", "A#", "B", "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#"]
SIGN_JUMP_PER_ZERO_CROSSING = 2
ZERO_STD_GUARD = 1e-12


class InstrumentMixer:
    # Read a .wav file and store its sample rate and samples.
    def __init__(self, path):
        self.fs, sig = wavfile.read(path)
        if sig.ndim > 1: # not sure if mono
            sig = sig[:, 0] # i think 0 is the left one... we only need one channel
        self.sig = sig.astype(float)


@dataclass(frozen=True)
class InstrumentRecognizerConfiguration:
    harmonic_count: int = 10
    harmonic_search_tolerance: float = 0.03
    envelope_window_duration: float = 0.01
    attack_start_level: float = 0.1
    attack_end_level: float = 0.9
    reference_a_freq: float = 440.0


@dataclass(frozen=True)
class ClassifierConfiguration:
    reference_features: list[list[float]]
    reference_labels: list[str]


class InstrumentRecognizer:
    def __init__(self, config):
        self.config = config

    # run the entire suite of methods.. abandoned
    def analyze(self, mixer):
        sig, fs = mixer.sig, mixer.fs
        pitch = self.estimate_pitch(sig, fs)
        harmonic_amplitudes, spectral_centroid = self.analyze_harmonics(sig, fs, pitch)
        attack_time, zero_crossing_rate = self.analyze_temporal(sig, fs)
        note_name, note_freq, deviation_cents = self.find_deviation(pitch)
        return {
            "pitch": pitch,
            "harmonic_amplitudes": harmonic_amplitudes,
            "spectral_centroid": spectral_centroid,
            "attack_time": attack_time,
            "zero_crossing_rate": zero_crossing_rate,
            "note_name": note_name,
            "note_freq": note_freq,
            "deviation_cents": deviation_cents,
        }

    # Estimate the fundamental frequency by finding the lag where the signal best matches a shifted copy of itself.
    # A parabola through the autocorrelation peak finds the period between samples for better precision.
    def estimate_pitch(self, sig, fs):
        centered_sig = sig - np.mean(sig)
        autocorrelation = np.correlate(centered_sig, centered_sig, mode="full")
        zero_lag_index = len(centered_sig) - 1
        autocorrelation = autocorrelation[zero_lag_index:]

        first_negative_lag = np.argmax(autocorrelation < 0)
        peak_lag = first_negative_lag + np.argmax(autocorrelation[first_negative_lag:])

        before_peak = autocorrelation[peak_lag - 1]
        at_peak = autocorrelation[peak_lag]
        after_peak = autocorrelation[peak_lag + 1]
        parabola_vertex_offset = (before_peak - after_peak) / (2 * (before_peak - 2 * at_peak + after_peak))

        period_in_samples = peak_lag + parabola_vertex_offset
        return fs / period_in_samples

    # Measure the strength of each harmonic relative to the fundamental from the windowed spectrum.
    # Also returns the spectral centroid, the magnitude-weighted average frequency (brightness).
    def analyze_harmonics(self, sig, fs, pitch):
        spectrum, freqs = make_spectrum_r(sig * np.hanning(len(sig)), fs)
        magnitude = np.abs(spectrum)

        lower_bound = 1 - self.config.harmonic_search_tolerance
        upper_bound = 1 + self.config.harmonic_search_tolerance

        harmonic_amplitudes = []
        for harmonic_number in range(1, self.config.harmonic_count + 1):
            harmonic_freq = harmonic_number * pitch
            in_search_band = (freqs > lower_bound * harmonic_freq) & (freqs < upper_bound * harmonic_freq)
            harmonic_amplitudes.append(np.max(magnitude[in_search_band]))

        fundamental_amplitude = harmonic_amplitudes[0]
        harmonic_amplitudes = np.array(harmonic_amplitudes) / fundamental_amplitude
        spectral_centroid = np.sum(freqs * magnitude) / np.sum(magnitude)

        return harmonic_amplitudes, spectral_centroid

    # Smooth the absolute signal into a loudness envelope and measure how long the note takes to rise (attack time).
    # We also counts how many times per second the signal crosses zero (zero-crossing rate).
    def analyze_temporal(self, sig, fs):
        window_length = int(self.config.envelope_window_duration * fs)
        moving_average = np.ones(window_length) / window_length
        envelope = np.convolve(np.abs(sig), moving_average, mode="same")
        envelope = envelope / np.max(envelope)

        attack_start_index = np.argmax(envelope >= self.config.attack_start_level)
        attack_end_index = np.argmax(envelope >= self.config.attack_end_level)
        attack_time = (attack_end_index - attack_start_index) / fs

        sign_jumps = np.abs(np.diff(np.sign(sig)))
        zero_crossings = np.sum(sign_jumps) / SIGN_JUMP_PER_ZERO_CROSSING
        sig_duration = len(sig) / fs
        zero_crossing_rate = zero_crossings / sig_duration

        return attack_time, zero_crossing_rate

    # Finds the nearest equal-tempered note to the estimated pitch.
    # Return its name, its precise frequency and how far off the pitch is in cents (positive is sharp).
    def find_deviation(self, pitch):
        reference_a_freq = self.config.reference_a_freq

        semitones_from_reference = int(round(SEMITONES_PER_OCTAVE * np.log2(pitch / reference_a_freq)))
        note_freq = reference_a_freq * 2 ** (semitones_from_reference / SEMITONES_PER_OCTAVE)

        cents_per_octave = SEMITONES_PER_OCTAVE * CENTS_PER_SEMITONE
        deviation_cents = cents_per_octave * np.log2(pitch / note_freq)
        note_name = NOTE_NAMES_FROM_A[semitones_from_reference % SEMITONES_PER_OCTAVE]

        return note_name, note_freq, deviation_cents


class InstrumentClassifier:
    # Store the reference recordings and compute each feature's mean and spread.
    # The reference features are scaled up front so they only need to be scaled once.
    def __init__(self, config):
        self.config = config
        reference_features = np.array(config.reference_features)
        self.feature_mean = np.mean(reference_features, axis=0)
        self.feature_std = np.std(reference_features, axis=0) + ZERO_STD_GUARD
        self.scaled_reference_features = self.scale(reference_features)

    # Standardize features to zero mean and unit spread using the reference statistics.
    # This makes features with different units (Hz, seconds) count equally in the distance.
    def scale(self, features):
        return (np.array(features) - self.feature_mean) / self.feature_std

    # Finds the reference recording closest to the given features (nearest neighbour).
    def classify(self, features):
        scaled_features = self.scale(features)
        distances = np.linalg.norm(self.scaled_reference_features - scaled_features, axis=1)
        closest_index = np.argmin(distances)
        return self.config.reference_labels[closest_index] # the labels