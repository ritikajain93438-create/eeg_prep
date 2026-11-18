import matplotlib.pyplot as plt
import numpy as np
from signal_stats import calculate_max, calculate_mean, calculate_min, count_peaks

fs = 250  # Sampling rate in Hz (samples per second)
duration = 4  # Duration in seconds
n = fs * duration  # Total number of samples (250 * 4 = 1000)

t = np.arange(n) / fs

rng = np.random.default_rng(42)

signal = (
    1.0 * np.sin(2 * np.pi * 10 * t)
    + 0.5 * np.sin(2 * np.pi * 60 * t)
    + rng.normal(0, 0.3, n)
)
np_mean = np.mean(signal)
np_max = np.max(signal)
np_min = np.min(signal)
np_std = np.std(signal)
print(f"NumPy Mean: {np_mean}")
print(f"NumPy Max: {np_max}")
print(f"NumPy Min: {np_min}")
print(f"NumPy Std Dev: {np_std}")
window_weights = np.ones(5) / 5
np_moving_avg = np.convolve(signal, window_weights, mode="valid")

py_mean = calculate_mean(signal.tolist())
py_max = calculate_max(signal.tolist())
py_min = calculate_min(signal.tolist())

assert np.isclose(py_mean, np_mean, rtol=1e-9), "Mean check failed!"
assert py_max == np_max, "Max check failed!"
assert py_min == np_min, "Min check failed!"

print("All NumPy vs Pure-Python statistical assertions passed successfully!")
#Creating figure size , 12 inches wide by 6 inches tall
plt.figure(figsize=(12, 6))

plt.plot(t[:250], signal[:250], label="Raw Signal...", color="lightgray", alpha=0.8)
plt.plot(t[:250], np_moving_avg[:250], label="5-Point Moving Average", color="blue", linewidth=2)
plt.title("Raw Signal vs 5-Point Moving Average (First 1 Second)")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)

plt.savefig("signal_plot.png", dpi=300)
print("Plot saved successfully as 'signal_plot.png'!")
plt.show()

# Compute the Real Fast Fourier Transform (FFT) of the signal
fft_vals = np.fft.rfft(signal)
fft_freqs = np.fft.rfftfreq(n, 1 / fs)
# Calculate the magnitude spectrum (absolute value of FFT results)
fft_magnitude = np.abs(fft_vals)

# Find the two largest peaks in the frequency spectrum
# We skip frequency index 0 (which is the DC offset/mean) to find our signal frequencies
peak_indices = np.argsort(fft_magnitude)[::-1]

# Filter out indices too close to 0 and find the top 2 distinct frequency peaks
peak1_freq = fft_freqs[peak_indices[0]]
# Ensure we pick the second peak that is distinctly separate from the first
for idx in peak_indices:
  if abs(fft_freqs[idx] - peak1_freq) > 5:
    peak2_freq = fft_freqs[idx]
    break

print(f"Detected Peak 1 Frequency: {peak1_freq:.2f} Hz")
print(f"Detected Peak 2 Frequency: {peak2_freq:.2f} Hz")

# Assert that the two largest peaks are within 0.5 Hz of 10 Hz and 60 Hz
assert (
    abs(peak1_freq - 10) <= 0.5 or abs(peak1_freq - 60) <= 0.5
), "Peak 1 check failed!"
assert (
    abs(peak2_freq - 10) <= 0.5 or abs(peak2_freq - 60) <= 0.5
), "Peak 2 check failed!"
print("FFT peak frequency assertions passed successfully!")

# Plot the frequency spectrum magnitude against frequency
plt.figure(figsize=(10, 5))
plt.plot(fft_freqs, fft_magnitude, color="purple")
plt.title("Frequency Spectrum (FFT Magnitude)")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.grid(True)
plt.savefig("signal_spectrum.png", dpi=300)
print("Spectrum plot saved successfully as 'signal_spectrum.png'!")
plt.show()
# Import count_peaks from your signal_stats.py
from signal_stats import count_peaks
# Threshold set at 0.5 as requested
threshold = 0.5
# Convert signal to list for count_peaks function
raw_signal_list = signal.tolist()
smoothed_signal_list = np_moving_avg.tolist()
# Count upward crossings for raw signal and moving average
raw_crossings = count_peaks(raw_signal_list, threshold)
smooth_crossings = count_peaks(smoothed_signal_list, threshold)

print(f"Raw Signal Upward Crossings: {raw_crossings}")
print(f"Moving Average Upward Crossings: {smooth_crossings}")
print(f"True number of 10 Hz cycles: 40")