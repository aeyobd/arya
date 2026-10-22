import itertools

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

from .colors import COLORS, MARKERS, FILL


def marker_styles():
    """Return a list of scatter kwargs (color, marker, fill) for each series."""
    styles = []
    for color, marker, fill in zip(COLORS, MARKERS, FILL):
        kwargs = {"color": color, "marker": marker}
        if not fill:
            kwargs["facecolor"] = "none"
            kwargs["edgecolor"] = color
        styles.append(kwargs)
    return styles


def reset_markers():
    global MARKER_CYCLE
    MARKER_CYCLE = itertools.cycle(marker_styles())


def next_marker():
    """Return the next scatter kwargs from the arya marker cycle."""
    return next(MARKER_CYCLE)


reset_markers()



_auto_locator_init = mpl.ticker.AutoLocator.__init__

def _auto_locator_125(self):
    mpl.ticker.MaxNLocator.__init__(self, nbins="auto", steps=[1, 2, 5, 10])


def use_125_ticks(enable=True):
    """Make the default tick locator avoid 2.5 steps (prefer 1, 2, 5).

    Patches matplotlib.ticker.AutoLocator globally; call with
    enable=False to restore matplotlib's default.
    """
    if enable:
        mpl.ticker.AutoLocator.__init__ = _auto_locator_125
    else:
        mpl.ticker.AutoLocator.__init__ = _auto_locator_init



class HueMap:
    """Map values to colours. norm may be "linear", "log", or bin edges."""
    def __init__(self, clim, norm="linear", cmap=None):
        if cmap is None:
            cmap = plt.get_cmap()
        elif isinstance(cmap, str):
            cmap = plt.get_cmap(cmap)

        if isinstance(norm, (tuple, list, np.ndarray)):
            norm = np.asarray(norm)
            xs = 0.5*(norm[1:] + norm[: -1])
            colors = cmap((xs-clim[0])/(clim[1] - clim[0]))
            cmap = mpl.colors.ListedColormap(colors)
            norm = mpl.colors.BoundaryNorm(norm, len(norm) - 1)
        elif norm == "linear":
            norm = mpl.colors.Normalize(vmin=clim[0], vmax=clim[1])
        elif norm == "log":
            norm = mpl.colors.LogNorm(vmin=clim[0], vmax=clim[1])

        self.mappable = mpl.cm.ScalarMappable(norm=norm, cmap=cmap)

    def __call__(self, val):
        return self.mappable.to_rgba(val)

    def colorbar(self, **kwargs):
        return plt.colorbar(mappable=self.mappable, **kwargs)



def _handle_color(handle):
    if isinstance(handle, mpl.lines.Line2D):
        return handle.get_color()

    c = np.atleast_2d(handle.get_edgecolor())
    if len(c) == 0 or c[0][3] == 0:
        c = np.atleast_2d(handle.get_facecolor())
    return c[0]


def color_labels(legend=None):
    """Colour each legend label to match its handle."""
    if legend is None:
        legend = plt.gca().get_legend()
    for text, handle in zip(legend.get_texts(), legend.legend_handles):
        text.set_color(_handle_color(handle))
    return legend


def hide_handles(legend=None):
    """Hide legend handles, e.g. after color_labels."""
    if legend is None:
        legend = plt.gca().get_legend()
    for handle in legend.legend_handles:
        handle.set_visible(False)
    legend.handlelength = 0
    return legend
