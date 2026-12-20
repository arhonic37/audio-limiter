import matplotlib.pyplot as plt; from matplotlib.widgets import CheckButtons, Slider; import numpy as np
sample_rate = 44100; frequency = 440; init_amp = 3.0; init_thresh = 0.7
t = np.linspace(0, 0.005, int(sample_rate * 0.005))
fig, ax = plt.subplots(figsize=(10, 6)); plt.subplots_adjust(bottom=0.28, right=0.78)
def compute_waves(amp, thresh):
  raw = amp * np.sin(2 * np.pi * frequency * t)
  hard = np.clip(raw, -thresh, thresh)
  soft = thresh * np.tanh(raw / thresh)
  return raw, hard, soft
raw_wave, hard_wave, soft_wave = compute_waves(init_amp, init_thresh)
(line_raw,) = ax.plot(t * 1000, raw_wave, "--", color="gray", label="Unprotected Input")
(line_hard,) = ax.plot(t * 1000, hard_wave, color="red", linewidth=2, label="Hard Clipper")
(line_soft,) = ax.plot(t * 1000, soft_wave, color="blue", linewidth=2, label="Soft Clipper")
line_pos_thresh = ax.axhline(init_thresh, color="black", linestyle=":", alpha=0.7)
line_neg_thresh = ax.axhline(-init_thresh, color="black", linestyle=":", alpha=0.7)
ax.set_ylim(-5.2, 5.2)
ax.set_title("Audio Signal Limiter")
ax.set_xlabel("Time (ms)")
ax.set_ylabel("Voltage (V)")
ax.grid(True)
ax.legend(loc="upper right")
ax_amp = plt.axes([0.18, 0.14, 0.55, 0.03])
ax_thresh = plt.axes([0.18, 0.08, 0.55, 0.03])
slider_amp = Slider(ax_amp, "Input Peak (V)", 0.2, 5.0, valinit=init_amp, valstep=0.1)
slider_thresh = Slider(ax_thresh, "Safe Limit (V)", 0.2, 3.0, valinit=init_thresh, valstep=0.1)
def update(val):
  amp = slider_amp.val
  thresh = slider_thresh.val
  raw, hard, soft = compute_waves(amp, thresh)
  line_raw.set_ydata(raw)
  line_hard.set_ydata(hard)
  line_soft.set_ydata(soft)
  line_pos_thresh.set_ydata([thresh, thresh])
  line_neg_thresh.set_ydata([-thresh, -thresh])
  fig.canvas.draw_idle()
slider_amp.on_changed(update)
slider_thresh.on_changed(update)
plt.show()