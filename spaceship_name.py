import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy.signal import hilbert
from scipy.signal.windows import hann

def show_name(filepath: str) -> None:
    '''
    Function that takes a wave file and prints the name in it.

    '''
    rate, data = wavfile.read(filepath) # Read the file
    if data.ndim > 1:
        data = data[:, 0]   # Since stereo has two channels, we choose the left one, since we dont care about the surround sound on our coffee mug.
    envelope = np.abs(hilbert(data)) ## The hilbert transformation
    plot_amount = 25

    plots = np.linspace(0, len(envelope)-1, plot_amount, dtype=int) # Gives me "plot_amount" evenly spaced numbers from 0 to lenght of envelope -1 (sinced its to be used for indexing.)
    sampled_envelope = envelope[plots] # Takes the values evenly spaced at "plots"
    plot_data = sampled_envelope
    width = 5
    spacing = 5.5
    x = np.arange(0, plot_amount * spacing, spacing) ## Creates a list of positions for each bar. based on the spacing and the amount of plots chosen


    ## We now plot the 
    plt.figure(figsize=[12,8])
    plt.bar(x=x, height=plot_data, width=width, color="blue")
    plt.bar(x=x, height=-plot_data, width=width, color="blue")
    plt.axis("off")
    plt.show()

if __name__ == "__main__":
    show_name("sounds/star_destroyer.wav")
