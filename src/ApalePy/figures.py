import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
from shared_styles import title_case
from matplotlib.collections import PathCollection
from matplotlib.container import BarContainer

class Figures:
    fig_count = 0        

    def apa_figure(self, ax, note=None, fig_number=None, fsize=10):
        assert isinstance(ax, plt.Axes), "ax must be a matplotlib Axes"
        assert ax.get_title(), "ax needs a title before styling"
        assert note is None or isinstance(note, str), "note must be a string or None"
        assert fig_number is None or (isinstance(fig_number, int) and fig_number > 0), "fig_number must be a positive integer or None"
        assert isinstance(fsize, (int, float)) and fsize > 0, "fsize must be a positive number"

        if fig_number is None:
            Figures.fig_count += 1
            fig_number = Figures.fig_count

        self.style_title(ax, fig_number, 12)
        self.style_axes(ax, fsize)
        self.style_axes_labels(ax, fsize)
        self.style_grayscale(ax)

        # rebuild legend with grayscale
        legend = ax.get_legend()
        if legend is not None:
            ax.legend(title=legend.get_title().get_text())
        self.style_legend(ax, fsize)

        # return note

    def style_title(self, ax, fig_number, fsize):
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
        ax.spines[['top', 'right']].set_visible(False)
        ax.grid(False)
        for label in ax.get_xticklabels() + ax.get_yticklabels():
            label.set_fontfamily("sans-serif")
            label.set_fontsize(fsize)

    def style_axes_labels(self, ax, fsize):
        assert ax.get_xlabel(), "x-axis needs a label"
        assert ax.get_ylabel(), "y-axis needs a label"

        ax.set_xlabel(title_case(ax.get_xlabel()), fontfamily="sans-serif", fontsize=fsize)
        ax.set_ylabel(title_case(ax.get_ylabel()), fontfamily="sans-serif", fontsize=fsize)
    
    def style_legend(self, ax, fsize, frame_on=False):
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
my_fig.apa_figure(ax, note=None, fig_number=None, fsize=10)
plt.show()
