import matplotlib.pyplot as plt

from .colors import COLORS, MARKERS, FILL, get_cmap, register_cmaps
from .helpers import (next_marker, reset_markers, marker_styles,
                      use_125_ticks, HueMap, color_labels, hide_handles)

register_cmaps()


def use(journal=None, tick_steps=True, latex=True):
    """Apply the arya style, optionally with a journal overlay.

    Equivalent to plt.style.use(["arya.base", f"arya.{journal}"]).
    tick_steps=True also enables use_125_ticks().
    """
    styles = ["arya.base"]
    if journal is not None:
        styles.append(f"arya.{journal}")
    plt.style.use(styles)

    if tick_steps:
        use_125_ticks()

    if not latex:
        plt.rcParams["text.usetex"] = False
