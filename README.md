Ritika Jain

- **Plain Python (`math.factorial` or standard integers):** Python automatically handles arbitrarily large integers by assigning more memory as numbers grow, which allows it to calculate `33!` precisely without overflow.
- **NumPy (`np.int64`):** Uses fixed 64-bit integer representation in memory. The value of `33!` exceeds the maximum limit for a signed 64-bit integer , causing integer overflow and returning an incorrect negative or wrapped value.

# Signal Statistics Project

This Python script generates, reads, and analyzes a noisy sine wave using only standard Python without relying on external libraries like NumPy or Pandas. 

## How to Run the Script
 The program will prompt you to type in custom values for the number of samples, frequency, and noise level. It will then automatically create a text file named `signal.txt`, calculate all the required statistics, run built-in self-checks, and print the results to your screen.

## Project Summary & Functionality
The script is broken down into steps. First, it generates a noisy wave using mathematical sine functions and a fixed random seed so that the output stays consistent every time it runs, saving the numbers line by line. Next, it includes a loading function that reads the saved file, ignores any empty or blank lines, and converts the text into a clean list of numbers. 

For data analysis, the script computes the mean, maximum, and minimum values using custom loops instead of relying on banned built-in shortcuts like `sum()`, `max()`, or `min()`. It also features a moving average function built with list slicing (defaulting to a window size of 5), a peak-counting function that tracks upward threshold crossings, and a binning tool that organizes the data into ordered `0.5`-wide frequency intervals. Finally, everything is tied together inside a main control function equipped with robust error handling for empty files and `assert` statements to verify that our custom math matches standard Python modules.
# Signal Analysis with NumPy and FFT

This project takes our previous pure-Python signal processing work and upgrades it using **NumPy**, **Matplotlib**, and **FFT (Fast Fourier Transform)** to analyze a noisy signal containing two different frequencies (10 Hz and 60 Hz).

## What This Project Does

1.Generates a Complex Signal: Creates a 4-second digital signal sampled at 250 Hz. The signal is a mix of a clean 10 Hz wave, a higher-frequency 60 Hz wave, and random background noise.
2.Computes Statistics: Calculates the mean, max, min, and standard deviation using NumPy, and uses `assert` statements to prove that our custom pure-Python functions match NumPy's built-in math.
3.Smooths Data with Convolution: Uses a 5-point moving average (`np.convolve`) to filter out rapid noise and smooth the signal.
4.Frequency Spectrum Analysis (FFT): Converts the signal from the time domain into the frequency domain using `np.fft.rfft`. It automatically detects the two largest frequency peaks and confirms they match our expected 10 Hz and 60 Hz components.
5.Threshold & Peak Counting: Counts how many times the signal crosses an upward threshold of `0.5`, comparing the noisy raw signal against the smoothed moving average.


(a) Why does fs = 250hz limit the highest frequency you can see?
Because of the Nyquist sampling rule, you can only capture frequencies up to half of your sampling rate (250 / 2 = 125). If a frequency is higher than that, it folds over and distorts the data.

(b) Why is a for-loop slower than a NumPy operation on the whole array?
Python for-loops check types and process numbers one by one, which is slow. NumPy handles arrays all at once using pre-compiled, highly optimized C code and hardware acceleration.

(c) Why is the raw peak count so much higher than 40, and why does smoothing help?
The raw signal jumps up and down rapidly because of random noise and the 60 Hz wave, causing extra threshold crossings. Smoothing averages out those jagged spikes so you can clearly see the true 10 Hz wave pattern (which has 40 cycles in 4 seconds).
##  Real EEG Spectral & Alpha Analysis (eeg_alpha.py) 

### 1. Sampling Rate and Maximum Observable Frequency
The sampling rate (`sfreq`, measured in Hertz, or samples per second) tells us how frequently the EEG amplifier measures voltage over time. By the Nyquist sampling theorem, the highest frequency you can observe without aliasing is half the sampling rate—the Nyquist frequency . Any frequency component at or above  cannot be uniquely resolved from discrete samples and wraps (aliases) into lower frequencies, distorting the spectrum.

### 2. Line-Noise Peak and Why It Appears
In the raw Welch PSD (1–80 Hz), a sharp narrowband spike appears at the power-line frequency (around 50 Hz or 60 Hz depending on regional mains supply and recording conditions). This happens because electrical wiring, power supplies, and surrounding equipment induce stray electromagnetic interference into the high-impedance EEG recording circuit and scalp leads. Applying a notch filter at that exact frequency suppresses this narrowband interference while leaving surrounding neural frequencies largely intact.

### 3. Alpha Power (8–13 Hz) with Eyes Closed vs. Eyes Open
At occipital channel `Oz`, mean alpha power (8–13 Hz) rises from **4.310e-11 V²/Hz** during eyes open (Run 1) to **5.441e-10 V²/Hz** during eyes closed (Run 2), giving an eyes-closed to eyes-open ratio of **12.6241**. Channel `Oz` sits over the visual cortex, where alpha oscillations are strongly linked to resting/idling visual networks: opening the eyes engages visual processing and suppresses alpha power, whereas closing the eyes reduces visual input and allows prominent alpha rhythms to appear.