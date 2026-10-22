# ARYA

Matplotlib style package for journal-quality astronomy publications (ApJ, MNRAS).

## Usage

```python
import arya
arya.use("apj")          # or "mnras", or arya.use() for the base style alone
```

The style files are also `.mplstyle` files, and may be directly used in matplotlib (>=3.7):
```python
import matplotlib.pyplot as plt
plt.style.use(["arya.base", "arya.apj"])
```

A working LaTeX installation is required (or turn off the RCParam `text.usetex`).

## Contents

- `arya.COLORS`: the colour cycle (also set as `axes.prop_cycle`)
- colormaps `arya`, `arya_r`, `arya_w`, `arya_wr`, registered on import
- `arya.next_marker()` / `arya.reset_markers()`: cycle of scatter kwargs
  (colour, marker, filled or open)
- `arya.HueMap(clim, norm)`: map values to colours; `.colorbar()` draws a matching colorbar
- `arya.color_labels(legend)`, `arya.hide_handles(legend)`: colour legend
  labels to match their handles, and hide the handles
- `arya.use_125_ticks()`: make default ticks avoid 2.5 steps
