import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
from .shared_styles import title_case, make_dir
from matplotlib.collections import PathCollection
from matplotlib.container import BarContainer

class Figures:
    """Apply APA-style formatting to matplotlib figures and save them.

    Provides methods that restyle an existing ``Axes`` to follow APA
    conventions: a bold figure number above an italic, title-cased,
    left-aligned title; no top or right spines; no grid; consistent
    font families; and a grayscale palette with distinct line styles so
    figures remain readable when printed in black and white. Styled
    figures can then be saved with :meth:`save_figure`.

    Attributes
    ----------
    fig_count : int
        Class-level counter used to auto-number figures when no explicit
        figure number is given. Shared across all instances and
        incremented each time :meth:`apa_figure` is called without
        ``fig_number``.

    Notes
    -----
    The axes must have a title, x-axis label, and y-axis label set before
    styling, otherwise an ``AssertionError`` is raised. Title casing is
    handled by ``shared_styles.title_case``, and output paths are built
    by ``shared_styles.make_dir``.

    Examples
    --------
    >>> import matplotlib.pyplot as plt
    >>> fig, ax = plt.subplots()
    >>> ax.plot([1, 2, 3], [2, 4, 8], label="Group A")
    >>> ax.set_title("effect of dose on response")
    >>> ax.set_xlabel("dose (mg)")
    >>> ax.set_ylabel("response")
    >>> ax.legend(title="condition")
    >>> figures = Figures()
    >>> figures.apa_figure(ax, fig_number=1)
    >>> figures.save_figure(fig, filename="dose_response")
    """

    fig_count = 0        

    def apa_figure(self, ax, fig_number=None, fsize=10, frameon=False):
        """Apply full APA styling to an Axes object.

        Parameters:
        -----------
        ax: matplotlib.axes.Axes
            The axes to style. Must already have title, x and y labels.
        fig_number: int or None (optional)
            Positive integer to use as the figure number. Increments with every call of this method. 
            If None, the current value of the attribute `fig_count` is used. Default is None.
        fsize: int or float (optional)
            Font size for tick labels, axis labels, and the legend. The title is always set at
            12. Defaults to 10.
        frameon: bool (optional)
            Whether to draw a border around the legend. Default is False.

        Returns:
        --------
        None
            The axes object is modified directly.

        Raises:
        -------
        AssertionError
            If ax is not an Axes object, has no title, lacks and x or y label.
            If fig_number is not a positive integer or None.
            If fsize is not a positive number.
        """

        assert isinstance(ax, plt.Axes), "ax must be a matplotlib Axes"
        assert ax.get_title(), "ax needs a title before styling"
        assert fig_number is None or (isinstance(fig_number, int) and fig_number > 0), "fig_number must be a positive integer or None"
        assert isinstance(fsize, (int, float)) and fsize > 0, "fsize must be a positive number"

        Figures.fig_count += 1
        if fig_number is None:
            fig_number = Figures.fig_count

        self.style_title(ax, fig_number, 12)
        self.style_axes(ax, fsize)
        self.style_axes_labels(ax, fsize)
        self.style_grayscale(ax)

        # rebuild legend with grayscale
        legend = ax.get_legend()
        if legend is not None:
            ax.legend(title=legend.get_title().get_text())
        self.style_legend(ax, fsize, frameon)

    def style_title(self, ax, fig_number, fsize):
        """Style the title in APA format with a figure number label.

        Parameters:
        -----------
        ax: matplotlib.axes.Axes
            The axes whose title is restlyed.
        fig_number: int
            Number displayed in the Figure number label.
        fsize: int or float
            Font size for both the title and Figure number label.

        Returns:
        --------
        None
            The axes is modified directly.
        """
        title = ax.get_title()
        ax.set_title("")

        gap = fsize
        line = fsize * 2

        ax.set_title(title_case(title), 
                     loc="left", 
                     pad=gap,
                     fontstyle="italic", 
                     fontfamily="serif", 
                     fontsize=fsize)

        ax.annotate(f"Figure {fig_number}",
                    xy=(0,1), 
                    xycoords="axes fraction",
                    xytext=(0, gap + line),
                    textcoords="offset points",
                    fontweight="bold",
                    fontfamily="serif",
                    fontsize=fsize)

    def style_axes(self, ax, fsize):
        """Remove top and right spines and grid, and set tick label fonts.

        Parameters:
        -----------
        ax: matplotlib.axes.Axes
            The axes to style.
        fsize: int or float
            Font size for both the x and y tick labels.

        Returns:
        --------
        None
            The axes is modified directly.
        """
        ax.spines[['top', 'right']].set_visible(False)
        ax.grid(False)
        for label in ax.get_xticklabels() + ax.get_yticklabels():
            label.set_fontfamily("sans-serif")
            label.set_fontsize(fsize)

    def style_axes_labels(self, ax, fsize):
        """Style the x and y axis labels in title-case and sets their font.

        Parameters:
        -----------
        ax: matplotlib.axes.Axes
            The axes whose labels are restlyed.
        fsize: int or float
            Font size for both axis labels.

        Returns:
        --------
        None
            The axes is modified directly.

        Raises:
        -------
        AssertionError
            If the x-axis or y-axis label is missing.
        """
        assert ax.get_xlabel(), "x-axis needs a label"
        assert ax.get_ylabel(), "y-axis needs a label"

        ax.set_xlabel(title_case(ax.get_xlabel()), fontfamily="sans-serif", fontsize=fsize)
        ax.set_ylabel(title_case(ax.get_ylabel()), fontfamily="sans-serif", fontsize=fsize)
    
    def style_legend(self, ax, fsize, frame_on=False):
        """Style the legend title, text, and frame.

        Parameters:
        -----------
        ax: matplotlib.axes.Axes
            The axes whose title is restlyed.
        fsize: int or float
            Font size for both the legend title and entries.
        frame_on: bool (optional)
            Whether to draw a border around the legend. Default is False.

        Returns:
        --------
        None
            The axes is modified directly.

        Raises:
        -------
        AssertionError
            If frame_on is not a bool.
        """
        assert isinstance(frame_on, bool), "frame_on must be True or False"

        legend = ax.get_legend()
        if legend is None:
            return

        legend.set_frame_on(frame_on) # border for legend

        title = legend.get_title()
        legend.set_title(title_case(title.get_text()))
        title.set_fontsize(fsize)
        title.set_fontfamily('sans-serif')

        plt.setp(legend.get_texts(), family='sans-serif', size=fsize)

    def style_grayscale(self, ax):
        """Style the figure in grayscale and change the point shape and line style as necessary.

        Parameters:
        -----------
        ax: matplotlib.axes.Axes
            The axes whose lines, points, and bars are recolored.

        Returns:
        --------
        None
            The axes is modified directly.
        """
        grays = ["0.0", "0.3", "0.5", "0.7"]  # 0 is black, 1 is white
        linestyles = ["-", "--", ":", "-.", (0, (5, 10))]

        # lines and their markers
        for i, line in enumerate(ax.lines):
            gray = grays[i % len(grays)]
            line.set_color(gray)
            line.set_markeredgecolor(gray)
            if line.get_markerfacecolor() != "none":  # keep hollow markers hollow
                line.set_markerfacecolor(gray)
            if line.get_linestyle() != "None":  # don't connect point-only plots
                line.set_linestyle(linestyles[i % len(linestyles)])

        # scatter points
        scatters = []
        for c in ax.collections:
            if isinstance(c, PathCollection):
                scatters.append(c)
        for i, points in enumerate(scatters):
            if points.get_array() is None:
                points.set_color(grays[i % len(grays)])
            else:  # points colored by a data value
                points.set_cmap("gray")

        # bars, one shade per group
        bars = []
        for c in ax.containers:
            if isinstance(c, BarContainer):
                bars.append(c)
        for i, group in enumerate(bars):
            for bar in group:
                bar.set_facecolor(grays[i % len(grays)])

    def save_figure(self, fig, filename="figure", target_dir=None, extension=".png", dpi=300):
        """Save a figure to disk and return the output path.

        Parameters: 
        -----------
        fig: matplotlib.figure.Figure
            The figure to save.
        filename: str (optional)
            Name of the output file, defaults to "figure".
        target_dir: str or pathlib.Path or None (optional)
            Directory to save the figure into. If None, the method makr_dir will 
            create a directory. Default is None.
        extension: str (optional)
            The file extension, defaults to ".png".
        dpi: int or float (optional)
            Resolution of the figure in dots per inch. Defaults to 300. 
        
        Returns:
        --------
        pathlib.Path
            Path of the saved file, as returned by the method ``make_dir``.

        Raises:
        -------
        AssertionError
            If fig is not an Figure object.
        """
        assert isinstance(fig, plt.Figure), "fig must be a matplotlib Fig"

        path = make_dir(filename, target_dir, extension)
        fig.savefig(path, dpi=dpi, bbox_inches="tight")
        return path

"""basic_fig = Figures()
donner = pd.read_csv(Path(__file__).parent / "donner.csv")
donner["age2"] = donner["age"] * 2

fig, bax = plt.subplots()
bax.scatter(donner["age"], donner["age2"], label='line')

bax.set_title("the link between minutes of practice and points on an exam: a look at the data")
bax.set_xlabel("number of minutes spent with a tutor")
bax.set_ylabel("total points earned on the exam")

bax.legend()
plt.show()"""

#-----------------------------------------------------------------

"""
my_fig = Figures()

donner = pd.read_csv(Path(__file__).parent / "donner.csv")
donner["age2"] = donner["age"] * 2

fig, ax = plt.subplots()
ax.scatter(donner["age"], donner["age2"], label='line')

ax.set_title("the link between minutes of practice and points on an exam: a look at the data")
ax.set_xlabel("number of minutes spent with a tutor")
ax.set_ylabel("total points earned on the exam")

ax.legend()

# testing the full function
my_fig.apa_figure(ax, fig_number=None, fsize=10)

saved_path = my_fig.save_figure(fig, filename="donner_scatter2")
print("Saved to:", saved_path)
print("Exists:", saved_path.exists())

plt.show()
"""