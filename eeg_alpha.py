import mne
import numpy as np

files_eyes_open = mne.datasets.eegbci.load_data(1 , [1])
files_eyes_closed = mne.datasets.eegbci.load_data(1 , [2])
raw_eo = mne.io.read_raw_edf(files_eyes_open[0], preload=True)
raw_ec = mne.io.read_raw_edf(files_eyes_closed[0], preload=True)
mne.datasets.eegbci.standardize(raw_eo.info)
mne.datasets.eegbci.standardize(raw_ec.info)
montage = mne.channels.make_standard_montage("standard_1005")
raw_eo.set_montage(montage, on_missing="ignore")
raw_ec.set_montage(montage, on_missing="ignore")
for label, raw in [("Eyes Open (Run 1)", raw_eo), ("Eyes Closed (Run 2)", raw_ec)]:
  sfreq = raw.info["sfreq"]
  n_channels = len(raw.ch_names)
  duration = raw.times[-1]
  print(
      f"{label} -> Sampling rate: {sfreq} Hz | Channels: {n_channels} |"
      f" Duration: {duration:.2f} s"
  )

  import matplotlib.pyplot as plt
  n_fft = 512

psd_eo = raw_eo.compute_psd(method="welch", fmin=1.0, fmax=80.0, n_fft=n_fft)
psd_ec = raw_ec.compute_psd(method="welch", fmin=1.0, fmax=80.0, n_fft=n_fft)
data_eo, freqs_eo = psd_eo.get_data(return_freqs=True)
data_ec, freqs_ec = psd_ec.get_data(return_freqs=True)
mean_all_eo = data_eo.mean(axis=0)
mean_all_ec = data_ec.mean(axis=0)
oz_matches = [ch for ch in raw_eo.ch_names if ch.upper() == "OZ"]
if not oz_matches:
  raise ValueError(f"Channel 'Oz' not found. Available: {raw_eo.ch_names}")
oz_ch = oz_matches[0]
oz_idx_eo = raw_eo.ch_names.index(oz_ch)
oz_idx_ec = raw_ec.ch_names.index(oz_ch)

oz_eo = data_eo[oz_idx_eo]
oz_ec = data_ec[oz_idx_ec]
fig, axes = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
axes[0].plot(freqs_eo, mean_all_eo, label="Eyes Open (Run 1)")
axes[0].plot(freqs_ec, mean_all_ec, label="Eyes Closed (Run 2)")
axes[0].set_title("Welch PSD (1–80 Hz) — Averaged Across All Channels")
axes[0].set_ylabel("PSD (V²/Hz)")
axes[0].set_yscale("log")
axes[0].legend()
axes[0].grid(True)
axes[0].plot(freqs_eo, mean_all_eo, label="Eyes Open (Run 1)")
axes[0].plot(freqs_ec, mean_all_ec, label="Eyes Closed (Run 2)")
axes[0].set_title("Welch PSD (1–80 Hz) — Averaged Across All Channels")
axes[0].set_ylabel("PSD (V²/Hz)")
axes[0].set_yscale("log")
axes[0].legend()
axes[0].grid(True)
plt.tight_layout()
plt.savefig("psd_eyes_open_vs_closed.png", dpi=300)
plt.show()

line_mask = (freqs_eo >= 45.0) & (freqs_eo <= 65.0)
line_freqs = freqs_eo[line_mask]
line_power_all = mean_all_eo[line_mask]

line_noise_freq = float(line_freqs[np.argmax(line_power_all)])
print(f"Detected line-noise peak frequency: {line_noise_freq:.2f} Hz")
raw_eo_notch = raw_eo.copy().notch_filter(freqs=line_noise_freq, verbose=False)
raw_ec_notch = raw_ec.copy().notch_filter(freqs=line_noise_freq, verbose=False)

psd_eo_notch = raw_eo_notch.compute_psd(
    method="welch", fmin=1.0, fmax=80.0, n_fft=n_fft, verbose=False
)
psd_ec_notch = raw_ec_notch.compute_psd(
    method="welch", fmin=1.0, fmax=80.0, n_fft=n_fft, verbose=False
)

data_eo_notch, freqs_eo_notch = psd_eo_notch.get_data(return_freqs=True)
data_ec_notch, freqs_ec_notch = psd_ec_notch.get_data(return_freqs=True)

mean_all_eo_notch = data_eo_notch.mean(axis=0)
mean_all_ec_notch = data_ec_notch.mean(axis=0)
oz_eo_notch = data_eo_notch[oz_idx_eo]
oz_ec_notch = data_ec_notch[oz_idx_ec]


fig, axes = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

axes[0].plot(freqs_eo_notch, mean_all_eo_notch, label="Eyes Open (Notched)")
axes[0].plot(freqs_ec_notch, mean_all_ec_notch, label="Eyes Closed (Notched)")
axes[0].axvline(
    line_noise_freq,
    color="red",
    linestyle="--",
    linewidth=1,
    label=f"Notch ({line_noise_freq:.1f} Hz)",
)
axes[0].set_title(
    f"Welch PSD After {line_noise_freq:.1f} Hz Notch — All Channels Average"
)
axes[0].set_ylabel("PSD (V²/Hz)")
axes[0].set_yscale("log")
axes[0].legend()
axes[0].grid(True)

axes[1].plot(freqs_eo_notch, oz_eo_notch, label="Eyes Open (Notched)")
axes[1].plot(freqs_ec_notch, oz_ec_notch, label="Eyes Closed (Notched)")
axes[1].axvline(
    line_noise_freq,
    color="red",
    linestyle="--",
    linewidth=1,
    label=f"Notch ({line_noise_freq:.1f} Hz)",
)
axes[1].set_title(
    f"Welch PSD After {line_noise_freq:.1f} Hz Notch — Channel {oz_ch}"
)
axes[1].set_xlabel("Frequency (Hz)")
axes[1].set_ylabel("PSD (V²/Hz)")
axes[1].set_yscale("log")
axes[1].legend()
axes[1].grid(True)

plt.tight_layout()
plt.savefig("psd_after_notch.png", dpi=300)
plt.show()


alpha_mask = (freqs_eo >= 8.0) & (freqs_eo <= 13.0)
alpha_mean_eo = float(np.mean(oz_eo_notch[alpha_mask]))
alpha_mean_ec = float(np.mean(oz_ec_notch[alpha_mask]))
alpha_ratio = alpha_mean_ec / alpha_mean_eo

print("\n--- Alpha Band (8-13 Hz) Summary at Channel Oz ---")
print(f"Eyes Open (Run 1) Mean Alpha Power:   {alpha_mean_eo:.3e} V²/Hz")
print(f"Eyes Closed (Run 2) Mean Alpha Power: {alpha_mean_ec:.3e} V²/Hz")
print(f"Eyes-Closed / Eyes-Open Ratio:        {alpha_ratio:.4f}")