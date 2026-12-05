from utils.synthesizer import *
from utils.notes import Notes

config = SynthesizerConfiguration(
    fs=44100,
    T_s=5,

    channels=[
        ChannelConfiguration(
            type="sinusoid",
            freq=MelodyConfiguration(
                melody=[
                    (Notes.C4, 2.0),
                    (Notes.E4, 2.0),
                    (Notes.G4, 2.0)
                ]
            ),
            amp=0.5
        )
    ],
    adsr=ADSRConfiguration(
        attack=0.5,
        decay=0.2,
        sustain=0.5,
        release=0.1
    )
)

synthesizer = Synthesizer(config)
synthesizer.generate()