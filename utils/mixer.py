from __future__ import annotations

from scipy.io import wavfile
from dataclasses import dataclass, field
from typing import Literal
from matplotlib import pyplot as plt
import numpy as np
from utils.utility import *


@dataclass(frozen=True)
class MixerConfiguration:
    fs: int = 44100
    T_s: int = 1
    tracks: list[TrackConfiguration] = field(default_factory=list)
    envelope: AutomationCurve | None = None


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

    def generate(self, path):
        self.t = get_time_vector(self.config.fs, self.config.T_s)

        for track in self.config.tracks:
            _, sig = wavfile.read(track.path)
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