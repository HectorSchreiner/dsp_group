from utils.synthesizer import *
from utils.mixer import *
from utils.notes import Notes

bass_melody = MelodyConfiguration(
    melody=[
        (Notes.D4S, 0.5),
        (Notes.A3S, 0.5),
        (Notes.D3S, 0.25),
        (Notes.F3, 0.125),
        (Notes.G3, 0.125),
        (Notes.G3S, 0.25),
        (Notes.A3S, 0.125),
        (Notes.G3S, 0.125),
        (Notes.G3, 0.25),
        (Notes.F3, 0.25),

        (Notes.G3, 1),
        (Notes.D4S, 1),
        (Notes.C4S, 0.25),
        (Notes.C4, 0.25),

        (Notes.G3, 0.5),
        (Notes.F3, 0.5),
        (Notes.D3S, 0.5),
        (Notes.F3, 0.5),
        (Notes.G3, 0.5),

        (Notes.D4S, 0.5),
        (Notes.A3S, 0.5),
        (Notes.F3, 0.25),
        (Notes.G3, 0.25),
        (Notes.G3S, 0.25),
        (Notes.A3S, 0.125),
        (Notes.G3S, 0.125),
        (Notes.G3, 0.25),
        (Notes.F3, 0.25),

        (Notes.G3, 0.25),
        (Notes.G3S, 0.25),
        (Notes.A3S, 0.25),
        (Notes.A2S, 0.25),
        (Notes.C3, 0.25),
        (Notes.D3, 0.25),
        (Notes.D3S, 0.25),
        (Notes.F3, 0.25),
        (Notes.G3, 0.25),
        (Notes.D3S, 0.25),

        (Notes.G3S, 0.25),
        (Notes.F3, 0.25),
        (Notes.D3S, 0.5),
        (Notes.D3, 1),
        (Notes.D3S, 0.5),

        (Notes.D3S, 0.5),
        (Notes.D3S, 0.25),
        (Notes.F3, 0.125),
        (Notes.G3, 0.125),
        (Notes.G3S, 0.25),
        (Notes.A3S, 0.125),
        (Notes.G3S, 0.125),
        (Notes.G3, 0.25),
        (Notes.F3, 0.25),

        (Notes.G3, 0.5),
        (Notes.D3S, 0.5),
        (Notes.A2S, 0.75),
        (Notes.C3, 0.125),
        (Notes.D3, 0.125),
        (Notes.D3S, 0.25),
        (Notes.D3, 0.125),
        (Notes.D3S, 0.125),

        (Notes.F3, 0.25),
        (Notes.G3, 0.25),
        (Notes.G3S, 0.5),
        (Notes.G3, 0.5),
        (Notes.G3S, 0.5),
        (Notes.A3S, 0.5),

        (Notes.D4S, 0.5),
        (Notes.A3S, 0.5),
        (Notes.D3S, 0.25),
        (Notes.F3, 0.125),
        (Notes.G3, 0.125),
        (Notes.G3S, 0.25),
        (Notes.A3S, 0.125),
        (Notes.G3S, 0.125),
        (Notes.G3, 0.25),
        (Notes.F3, 0.25),

        (Notes.G3, 0.25),
        (Notes.A3S, 0.25),
        (Notes.D4S, 0.25),
        (Notes.A3S, 0.25),
        (Notes.C4, 0.25),
        (Notes.D4, 0.25),
        (Notes.D4S, 0.25),
        (Notes.F4, 0.25),

        (Notes.G4, 0.25),
        (Notes.D4S, 0.25),
        (Notes.G4S, 0.25),
        (Notes.F4, 0.25),
        (Notes.A4S, 0.5),
        (Notes.A3S, 0.5),

        (Notes.D3S, 2.25),
    ]
)

mid_melody = MelodyConfiguration(
    melody=[
        (Notes.NONE, 2.5),

        (Notes.D4S, 0.5),
        (Notes.A3S, 0.5),
        (Notes.F4, 0.25),
        (Notes.G4, 0.25),
        (Notes.G4S, 0.25),
        (Notes.A4S, 0.125),
        (Notes.G4S, 0.125),
        (Notes.G4, 0.25),
        (Notes.F4, 0.25),

        (Notes.D4S, 0.25),
        (Notes.A3S, 0.5),
        (Notes.D4, 0.5),
        (Notes.D4S, 0.25),
        (Notes.C4S, 0.25),
        (Notes.C4, 0.25),
        (Notes.C4S, 0.75),


        (Notes.C4, 0.25),
        (Notes.A3S, 0.5),
        (Notes.NONE, 1.5),

        (Notes.D4S, 0.5),
        (Notes.A3S, 0.5),
        (Notes.D4S, 0.25),
        (Notes.F4, 0.25),
        (Notes.G4, 0.25),
        (Notes.G4S, 0.25),
        (Notes.A4S, 0.25),
        (Notes.G4, 0.25),

        (Notes.C5, 0.25),
        (Notes.G4S, 0.25),
        (Notes.A4S, 0.5),
        (Notes.A4S, 1.5),

        (Notes.NONE, 1.5),
        (Notes.A3S, 0.5),

        (Notes.D4S, 0.5),
        (Notes.A3S, 0.5),
        (Notes.F4, 0.25),
        (Notes.G4, 0.25),
        (Notes.G4S, 0.25),
        (Notes.A4S, 0.125),
        (Notes.G4S, 0.125),
        (Notes.G4, 0.25),
        (Notes.F4, 0.25),

        (Notes.D4S, 0.25),
        (Notes.A3S, 0.5),
        (Notes.C4S, 0.5),
        (Notes.D4S, 0.25),
        (Notes.C4S, 0.25),
        (Notes.C4, 0.25),
        (Notes.C4S, 0.75),

        (Notes.C4, 0.25),
        (Notes.A3S, 0.5),
        (Notes.NONE, 0.625),
        (Notes.A3S, 0.125),
        (Notes.C4, 0.125),
        (Notes.D4, 0.125),
        (Notes.D4S, 0.25),
        (Notes.F4, 0.25),

        (Notes.G4, 0.25),
        (Notes.D4S, 0.25),
        (Notes.G4S, 0.25),
        (Notes.G4, 0.125),
        (Notes.G4S, 0.125),
        (Notes.A4S, 0.25),
        (Notes.C5, 0.125),
        (Notes.D5, 0.125),
        (Notes.D5S, 0.25),
        (Notes.D5, 0.125),
        (Notes.C5, 0.125),

        (Notes.A4S, 1),
        (Notes.G4S, 0.5),
        (Notes.F4, 0.5),

        (Notes.F4, 0.5),
        (Notes.G4, 1.75),
    ]
)

high_melody = MelodyConfiguration(
    melody=[
        (Notes.NONE, 2.5),

        (Notes.NONE, 2.5),

        (Notes.NONE, 0.125),
        (Notes.A4S, 0.125),
        (Notes.C5, 0.125),
        (Notes.D5, 0.125),
        (Notes.D5S, 0.25),
        (Notes.D5, 0.125),
        (Notes.D5S, 0.125),
        (Notes.F5, 0.25),
        (Notes.D5S, 0.125),
        (Notes.F5, 0.125),
        (Notes.G5, 0.25),
        (Notes.G5S, 0.5),
        (Notes.G5, 0.125),
        (Notes.G5S, 0.125),

        (Notes.A5S, 0.25),
        (Notes.D6S, 0.5),
        (Notes.D6, 0.125),
        (Notes.C6, 0.125),
        (Notes.A5S, 0.125),
        (Notes.G5S, 0.125),
        (Notes.G5, 0.125),
        (Notes.G5S, 0.125),
        (Notes.G5, 0.5),
        (Notes.NONE, 0.5),

        (Notes.NONE, 0.5),
        (Notes.D5S, 0.5),
        (Notes.A5S, 1),
        (Notes.D6S, 0.75),

        (Notes.D6, 0.125),
        (Notes.C6, 0.125),
        (Notes.A5S, 0.25),
        (Notes.G5S, 0.25),
        (Notes.G5, 0.25),
        (Notes.G5S, 0.25),
        (Notes.G5, 1),

        (Notes.NONE, 2),

        (Notes.NONE, 2.25),
        (Notes.D5S, 0.25),

        (Notes.A5S, 0.75),
        (Notes.G5S, 0.125),
        (Notes.G5, 0.125),
        (Notes.G5S, 0.25),
        (Notes.G5, 0.25),
        (Notes.F5, 0.25),
        (Notes.D5S, 0.25),
        (Notes.D5S, 1),

        (Notes.NONE, 1.75),
        (Notes.A5S, 0.25),

        (Notes.G5S, 0.125),
        (Notes.G5, 0.125),
        (Notes.F5, 0.125),
        (Notes.D5S, 0.125),
        (Notes.D5S, 0.5),
        (Notes.C6, 0.25),
        (Notes.A5S, 0.125),
        (Notes.G5S, 0.125),
        (Notes.G5, 0.25),
        (Notes.G5S, 0.25),

        (Notes.G5, 0.25),
        (Notes.D5S, 0.25),
        (Notes.D5, 0.25),
        (Notes.C5, 0.125),
        (Notes.D5, 0.125),
        (Notes.D5S, 0.25),
        (Notes.A4S, 0.25),
        (Notes.G4S, 0.25),
        (Notes.A4S, 0.25),

        (Notes.A4S, 2.25)
    ]
)

melody_config = SynthesizerConfiguration(
    fs=44100,
    T_s=40,

    channels=[
        ChannelConfiguration(
            type="square",
            freq=bass_melody,
            amp=0.5,
            adsr=ADSRConfiguration(
                attack=0.01,
                decay=0.01,
                sustain=0.4,
                release=0.1
            )
        ),
        ChannelConfiguration(
            type="square",
            freq=mid_melody,
            amp=0.2,
            adsr=ADSRConfiguration(
                attack=0.01,
                decay=0.01,
                sustain=0.5,
                release=0.1
            )
        ),
        ChannelConfiguration(
            type="sawtooth",
            freq=high_melody,
            amp=0.2,
            adsr=ADSRConfiguration(
                attack=0.01,
                decay=0.01,
                sustain=0.6,
                release=0.1
            )
        )
    ]
)

computer_melody1 = MelodyConfiguration(
    melody=[
        (Notes.C6, 0.1),
        (Notes.G6, 0.1),
        (Notes.D6, 0.1),
        (Notes.B6, 0.1),
        (Notes.E6, 0.1),
        (Notes.C6, 0.1),
        (Notes.B6, 0.1),
        (Notes.C5, 0.1),
    ]
)

computer_melody2 = MelodyConfiguration(
    melody=[
        (Notes.NONE, 1),
        (Notes.C4, 0.3),
        (Notes.C4, 0.3),
        (Notes.NONE, 1),
        (Notes.C4, 0.4),
        (Notes.E4, 0.4),
        (Notes.G4, 0.4),
        (Notes.C5, 0.4),
    ]
)

machine_config = SynthesizerConfiguration(
    fs=44100,
    T_s=5,
    channels=[
        ChannelConfiguration(
            type="sinusoid",
            freq=computer_melody1,
            amp=0.5,
            adsr=ADSRConfiguration(
                attack=0.01,
                decay=0.05,
                sustain=0.4,
                release=0.01
            )
        ),
        ChannelConfiguration(
            type="square",
            freq=computer_melody2,
            amp=0.2,
            adsr=ADSRConfiguration(
                attack=0.01,
                decay=0.1,
                sustain=0.8,
                release=0.01
            )
        )
    ]
)

spaceship_config = SynthesizerConfiguration(
    fs=44100,
    T_s=40,
    channels=[
        ChannelConfiguration(
            type="sinusoid",
            freq=110
        ),
        ChannelConfiguration(
            type="sinusoid",
            freq=113
        )
    ],
    adsr=ADSRConfiguration(
        attack=0.8,
        decay=0.5,
        sustain=1.0,
        release=1.5
    ),
    filters=[
        FilterConfiguration(
            filter_type="lowpass",
            start_freq=OscillatorConfiguration(
                const=1200,
                coef=700,
                channel=ChannelConfiguration(
                    type="sinusoid",
                    freq=0.12
                )
            ),
            order=2
        ),
        FilterConfiguration(
            filter_type="bandpass",
            start_freq=OscillatorConfiguration(
                const=150,
                coef=100,
                channel=ChannelConfiguration(
                    type="sinusoid",
                    freq=0.2
                )
            ),
            stop_freq=OscillatorConfiguration(
                const=900,
                coef=400,
                channel=ChannelConfiguration(
                    type="sinusoid",
                    freq=0.2
                )
            ),
            order=2
        )
    ]
)
narrow_noise_config = SynthesizerConfiguration(
    fs=44100,
    T_s=40,
    channels=[
        ChannelConfiguration(
            type="noise",
            freq=110
        )
    ],
    filters=[
        FilterConfiguration(
            filter_type="bandpass",
            start_freq=6000,
            stop_freq=8000,
            a=0,
            order=2
        )
    ]
)


broad_noise_config = SynthesizerConfiguration(
    fs=44100,
    T_s=40,
    channels=[
        ChannelConfiguration(
            type="noise",
            freq=110
        )
    ]
)

mix_config = MixerConfiguration(
    fs = 44100,
    T_s = 40,
    tracks = [
        TrackConfiguration(
            path="sounds/spaceship.wav",
            envelope=AutomationCurve([
                AutomationPoint(1.0, 0.0)
            ])
        ),
        TrackConfiguration(
            path="sounds/melody.wav",
            envelope=AutomationCurve([
                AutomationPoint(0.0, 0.0),
                AutomationPoint(0.0, 5.0),
                AutomationPoint(1.0, 10.0)
            ])
        ),
        TrackConfiguration(
            path="sounds/machine.wav",
            envelope=AutomationCurve([
                AutomationPoint(1.0, 0.0)
            ]),
            start=10
        ),
        TrackConfiguration(
            path="sounds/narrow_noise.wav",
            envelope=AutomationCurve([
                AutomationPoint(1.0, 0.0)
            ])
        )
    ],
    envelope=AutomationCurve([
        AutomationPoint(1.0, 0.0),
        AutomationPoint(1.0, 5.0),
        AutomationPoint(0.0, 6.0),
        AutomationPoint(0.0, 9.0),
        AutomationPoint(1.0, 10.0)
    ])
)
