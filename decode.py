#next steps- try with a noisy signal 
#add bandpass filter to isolate the frequency range of interest

import scipy
import scipy.signal
import numpy as np
import soundfile as sf

audio, fs = sf.read("output.wav");  
analytic_signal = scipy.signal.hilbert(audio)
instantaneous_phase = np.unwrap(np.angle(analytic_signal))
instantaneous_frequency = np.diff(instantaneous_phase) / (2.0 * np.pi) * fs
time = np.arange(len(instantaneous_frequency)) / fs
fmax = 2300  # maximum frequency for normalization- 2300 for black
fmin = 1500  # minimum frequency for normalization -1500 for white

import matplotlib.pyplot as plt

plt.plot(time, instantaneous_frequency)
plt.ylim(1000, 2400)
plt.xlim(1.9, 3.0)
plt.xlabel("Time (s)")
plt.ylabel("Frequency (Hz)")
plt.show()

#make cutoff frequency 1350 HZ 
cutoff_frequency = 1350
data = np.array(instantaneous_frequency)
mask = data < cutoff_frequency

d = np.diff(mask.astype(int))
start = np.where(d == 1)[0]
end = np.where(d == -1)[0]
durations = ((end - start) / fs)*1000

keep =  (durations > 5) & (durations < 15)

sync_starts = start[keep] 
sync_ends = end[keep]

#drops sync before image starts 
line_starts = sync_starts[1:]

#red
r_offset = (9 + 1.5) / 1000 * fs       # sync + gap, ms -> samples (about 463) 
#blue
b_offset = ((-138.24)) / 1000 * fs       # sync + gap, ms -> samples (about 463)
#green
g_offset = (-138.24 - 1.5 - 138.24)/ 1000 * fs       # sync + gap, ms -> samples (about 463)

pixel = (138.24 / 320) / 1000 * fs          # same for all three colors
offsets = [r_offset, g_offset, b_offset]  

#loop through each line and pixel to fill the image array
img = np.zeros((256, 320, 3))
for i in range(256):                # each line
    for j in range(320):            # each pixel in that line
        for c in range(3):
            a = int(line_starts[i] + offsets[c] + j * pixel)
            b = int(line_starts[i] + offsets[c] + (j + 1) * pixel)
            img[i, j, c] = instantaneous_frequency[a:b].mean()

rgb = np.array (img- fmin) / (fmax - fmin)
rgb = np.clip(rgb, 0, 1)

plt.imshow(rgb)
plt.show()

