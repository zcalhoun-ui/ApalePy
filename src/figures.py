
import matplotlib.pyplot as plt

class Figures:
    fig_count = 0        

    def apa_figure(self, ax, title, note=None, fig_number=None, fsize=10):
        Figures.fig_count += 1
        if fig_number is None:
            fig_number = Figures.fig_count

        self.style_axes(ax, fsize)
        self.style_axes_labels(ax, fsize)
        self.style_legend(ax, fsize)
        ax.set_title("") # APA title is outside of the image

    def style_axes(self, ax, fsize):
        ax.spines[['top', 'right']].set_visible(False)
        ax.grid(False)
        ax.tick_params(axis="both", labelsize=fsize)
        for label in ax.get_xticklabels() + ax.get_yticklabels():
            label.set_fontfamily("sans-serif")

    def style_axes_labels(self, ax, fsize):
        ax.set_xlabel(title_case(ax.get_xlabel()), fontfamily="sans-serif", fontsize=fsize)
        ax.set_ylabel(title_case(ax.get_ylabel()), fontfamily="sans-serif", fontsize=fsize)
    
    def style_legend(self, ax, fsize):
        legend = ax.get_legend()
        if legend is None:
            return

        legend.set_frame_on(False)

        title = legend.get_title()
        title.set_text(title_case(legend.get_title().get_text())) #legend.get.title() returns a Text object, so we need to use .get_text() to get a string
        title.set_fontsize(fsize)
        
        for text in legend.get_texts():
            text.set_fontsize(fsize)

    