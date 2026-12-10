from __future__ import annotations

from scipy.io import wavfile
from dataclasses import dataclass, field
from typing import Literal
from matplotlib import pyplot as plt
import numpy as np
from utils.utility import *
from utils.filters import *


@dataclass(frozen=True)
class MixerConfiguration:
    fs: int = 44100
    T_s: int = 1
    tracks: list[TrackConfiguration] = field(default_factory=list)
    envelope: AutomationCurve | None = None
    filters: list[MixerFilterConfiguration] = field(default_factory=list)


@dataclass(frozen=True)
class MixerFilterConfiguration:
    filter_type: Literal[
        "lowpass",
        "highpass",
        "bandpass",
        "bandstop",
        "allpass"
    ]
    start_freq: AutomationCurve
    stop_freq: AutomationCurve
    a: int = 0.0
    order: int = 4


@dataclass(frozen=True)
class TrackConfiguration:
    path: str
    start: int = 0
    envelope: AutomationCurve | None = None


class AutomationCurve:
    def __init__(self, points):
        self.points = points

    def sample(self, t):
        result = []
        for time in t:
            if time <= self.points[0].time:
                result.append(self.points[0].value)
                continue

            if time >= self.points[-1].time:
                result.append(self.points[-1].value)
                continue

            flag = False
            for a, b in zip(self.points[:-1], self.points[1:]):
                if a.time <= time and time <= b.time:
                    frac = (time - a.time) / (b.time - a.time)
                    result.append(a.value + frac * (b.value - a.value))
                    flag = True
                    break
            if flag:
                continue

            result.append(0.0)
        return np.array(result)


@dataclass(frozen=True)
class AutomationPoint:
    value: float
    time: float


class Mixer:
    def __init__(self, config):
        self.config = config
        self.signals = []
        self.envelopes = []
        self.envelope_signals = []
        self.sum_filtered_signals = []
        self.sum_filter_start_automations = []
        self.sum_filter_stop_automations = []

    def generate(self, path):
        self.t = get_time_vector(self.config.fs, self.config.T_s)

        for track in self.config.tracks:
            _, sig = wavfile.read(track.path)
            if np.issubdtype(sig.dtype, np.integer):  # int16 files to [-1, 1] like the float tracks
                sig = sig / np.iinfo(sig.dtype).max
            sig = np.concatenate((np.zeros(track.start * self.config.fs), sig))
            if len(sig) > len(self.t):
                sig = sig[:len(self.t)]
            elif len(sig) < len(self.t):
                sig = zero_pad(sig, len(self.t))
            envelope = track.envelope.sample(self.t)
            envelope_sig = sig * envelope

            self.signals.append(sig)
            self.envelopes.append(envelope)
            self.envelope_signals.append(envelope_sig)

        self.sum_sig = np.array(sum(self.envelope_signals))
        self.sum_sig = self.sum_sig / np.max(self.sum_sig)
        self.sum_envelope = self.config.envelope.sample(self.t)
        self.sum_envelope_sig = self.sum_sig * self.sum_envelope

        self.sum_filtered_sig = self.sum_envelope_sig
        for filter in self.config.filters:
            self.sum_filtered_sig = self.get_filtered_signal(filter, self.sum_filtered_sig)
            self.sum_filtered_signals.append(self.sum_filtered_sig)
            self.sum_filter_start_automations.append(filter.start_freq.sample(self.t))
            self.sum_filter_stop_automations.append(filter.stop_freq.sample(self.t))

        wavfile.write(path, self.config.fs, self.sum_envelope_sig.astype(np.float32))


    def show_plot(self):
        fig = plt.figure(figsize=(20, 10), layout="constrained")
        gs = fig.add_gridspec(8, len(self.config.tracks))

        top_axes = []
        for i in range(len(self.config.tracks)):
            column = []
            for j in range(3):
                ax = fig.add_subplot(gs[j, i])
                ax.set_ylim(-1.2, 1.2)
                match j:
                    case 0:
                        ax.plot(self.t, self.signals[i], color="black")
                        ax.set_title(f"Signal (track {i+1})")
                    case 1:
                        ax.plot(self.t, self.envelopes[i], color="black")
                        ax.set_title(f"Envelope (track {i+1})")
                        ax.set_ylim(-0.2, 1.2)
                    case 2:
                        ax.plot(self.t, self.envelope_signals[i], color="black")
                        ax.set_title(f"Signal with envelope (track {i+1})")
                column.append(ax)
            top_axes.append(column)

        bottom_axes = []
        for i in range(3):
            ax = fig.add_subplot(gs[4+i, 0:len(self.config.tracks)])
            ax.set_ylim(-1.2, 1.2)
            match i:
                case 0:
                    ax.set_ylim(-1.2, 1.2)
                    ax.plot(self.t, self.sum_sig, color="b")
                    ax.set_title("Sum signal")
                case 1:
                    ax.plot(self.t, self.sum_envelope, color="b")
                    ax.set_title("Sum envelope")
                    ax.set_ylim(-0.2, 1.2)
                case 2:
                    ax.plot(self.t, self.sum_envelope_sig, color="b")
                    ax.set_title("Sum signal with envelope")
            bottom_axes.append(ax)

        plt.suptitle("Full mixer plot", fontsize=14)
        plt.show()

    # Filter a signal based on a filter configuration
    def get_filtered_signal(self, filter, sig):

        # In the case cutoff is given as an oscillator configuration generate a signal for that parameter
        start_freq = filter.start_freq.sample(self.t)
        stop_freq = filter.stop_freq.sample(self.t)

        match filter.filter_type:
            case "lowpass":
                sig, _ = lowpass_butter(sig, self.config.fs, start_freq, filter.order)
            case "highpass":
                sig, _ = highpass_butter(sig, self.config.fs, stop_freq, filter.order)
            case "bandpass":
                sig, _ = bandpass_butter(sig, self.config.fs, tuple(zip(start_freq, stop_freq)), filter.order)
            case "allpass":
                sig, _ = allpass(sig, filter.a)
            case "bandstop":
                sig, _ = bandstop_butter(sig, self.config.fs, tuple(zip(start_freq, stop_freq)), filter.order)
        return sig