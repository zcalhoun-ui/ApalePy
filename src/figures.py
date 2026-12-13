import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd
from shared_styles import title_case

class Figures:
    fig_count = 0        

    def apa_figure(self, ax, note=None, fig_number=None, fsize=10):
        Figures.fig_count += 1
        if fig_number is None:
            fig_number = Figures.fig_count

        self.style_title(ax, 12)
        self.style_axes(ax, fsize)
        self.style_axes_labels(ax, fsize)
        self.style_legend(ax, fsize)

        # return figure note

    def style_title(self, ax, fsize):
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

        ax.annotate(f"Figure {self.fig_count}",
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
        ax.set_xlabel(title_case(ax.get_xlabel()), fontfamily="sans-serif", fontsize=fsize)
        ax.set_ylabel(title_case(ax.get_ylabel()), fontfamily="sans-serif", fontsize=fsize)
    
    def style_legend(self, ax, fsize, frame_on=False):
        legend = ax.get_legend()
        if legend is None:
            return

        legend.set_frame_on(frame_on) # border for legend

        title = legend.get_title()
        legend.set_title(title_case(title.get_text()))
        title.set_fontsize(fsize)
        title.set_fontfamily('sans-serif')

        plt.setp(legend.get_texts(), family='sans-serif', size=fsize)

my_fig = Figures()
donner = pd.read_csv(Path(__file__).parent / "donner.csv")
donner["age2"] = donner["age"] * 2

fig, ax = plt.subplots()
ax.scatter(donner["age"], donner["age2"], label='test')

ax.set_title("testing our class this is so great and fun")
ax.set_xlabel("this is a test y-label")
ax.set_ylabel("this is a test x-label")

ax.legend()

# testing the full function
my_fig.apa_figure(ax, note=None, fig_number=None, fsize=10)
plt.show()
