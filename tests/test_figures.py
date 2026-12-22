import matplotlib
matplotlib.use("Agg")  # no plot windows during tests

import matplotlib.pyplot as plt
import pytest
from matplotlib.colors import to_rgba

from ApalePy.figures import Figures
from ApalePy.shared_styles import title_case


@pytest.fixture
def my_ax():
    fig, ax = plt.subplots()
    ax.set_title("the link between minutes of practice and points on an exam: a look at the data")
    yield fig, ax
    plt.close(fig)

@pytest.fixture
def ax_with_legend(my_ax):
    fig, ax = my_ax
    ax.plot([1, 2, 3], [2, 4, 8], label="group a")
    ax.legend(title="treatment group")
    return ax

def test_title_case(my_ax):
    fig, ax = my_ax
    my_fig = Figures()
    
    my_fig.style_title(ax, 4, 10)

    assert ax.get_title(loc="left") == 'The Link Between Minutes of Practice and Points on an Exam: a Look at the Data'
    assert ax.get_title() == ""

def test_title_adds_figure_label(my_ax):
    fig, ax = my_ax
    my_fig = Figures()
    
    my_fig.style_title(ax, 4, 10)

    assert len(ax.texts) == 1
    label = ax.texts[0]
    assert label.get_text() == "Figure 4"
    assert label.get_fontweight() == "bold"

def test_title_style(my_ax):
    fig, ax = my_ax
    my_fig = Figures()
    
    my_fig.style_title(ax, 4, 10)

    title = ax._left_title

    assert title.get_fontstyle() == "italic"
    assert title.get_fontfamily() == ["serif"]
    assert title.get_fontsize() == 10

def test_axes_spines(my_ax):
    fig, ax = my_ax
    my_fig = Figures()
    
    my_fig.style_axes(ax, 10)

    assert not ax.spines["top"].get_visible()
    assert not ax.spines["right"].get_visible()
    assert ax.spines["left"].get_visible()
    assert ax.spines["bottom"].get_visible()

def test_axes_tick_font(my_ax):
    fig, ax = my_ax
    my_fig = Figures()
    
    my_fig.style_axes(ax, 8)

    labels = ax.get_xticklabels() + ax.get_yticklabels()
    assert labels  # make sure there is something to check
    for label in labels:
        assert label.get_fontfamily() == ["sans-serif"]
        assert label.get_fontsize() == 8

def test_no_grid_lines(my_ax):
    fig, ax = my_ax
    my_fig = Figures()
    ax.grid(True)  # turn the grid on so there is something to remove
    
    my_fig.style_axes(ax, 10)

    gridlines = ax.get_xgridlines() + ax.get_ygridlines()
    assert gridlines
    for line in gridlines:
        assert not line.get_visible()

def test_axes_labels(my_ax):
    fig, ax = my_ax
    my_fig = Figures()
    ax.set_xlabel("number of minutes spent with a tutor")
    ax.set_ylabel("total points earned on the exam")

    my_fig.style_axes_labels(ax, 10)

    assert ax.get_xlabel() == "Number of Minutes Spent With a Tutor"
    assert ax.get_ylabel() == "Total Points Earned on the Exam"

def test_legend_title_case(ax_with_legend):
    Figures().style_legend(ax_with_legend, 8)

    title = ax_with_legend.get_legend().get_title()
    assert title.get_text() == "Treatment Group"


def test_legend_sets_fonts(ax_with_legend):
    Figures().style_legend(ax_with_legend, 8)

    legend = ax_with_legend.get_legend()
    for text in [legend.get_title()] + list(legend.get_texts()):
        assert text.get_fontfamily() == ["sans-serif"]
        assert text.get_fontsize() == 8

def test_legend_frame_off_default(ax_with_legend):
    Figures().style_legend(ax_with_legend, 8)

    assert not ax_with_legend.get_legend().get_frame_on()


def test_style_legend_frame_on(ax_with_legend):
    Figures().style_legend(ax_with_legend, 8, frame_on=True)

    assert ax_with_legend.get_legend().get_frame_on()

def test_grayscale_lines(my_ax):
    fig, ax = my_ax
    ax.plot([1, 2, 3], [1, 2, 3], color="red")
    ax.plot([1, 2, 3], [2, 4, 6], color="blue")

    Figures().style_grayscale(ax)

    first, second = ax.lines
    assert first.get_color() == "0.0"
    assert second.get_color() == "0.3"
    assert first.get_linestyle() == "-"
    assert second.get_linestyle() == "--"

def test_grayscale_scatter(my_ax):
    fig, ax = my_ax
    first = ax.scatter([1, 2], [1, 2], color="red")
    second = ax.scatter([1, 2], [2, 4], color="blue")

    Figures().style_grayscale(ax)

    assert tuple(first.get_facecolor()[0]) == to_rgba("0.0")
    assert tuple(second.get_facecolor()[0]) == to_rgba("0.3")

def test_grayscale_bars(my_ax):
    fig, ax = my_ax
    first = ax.bar([1, 2], [3, 4], color="red")
    second = ax.bar([3, 4], [5, 6], color="blue")

    Figures().style_grayscale(ax)

    for bar in first:
        assert bar.get_facecolor() == to_rgba("0.0")
    for bar in second:
        assert bar.get_facecolor() == to_rgba("0.3")

def test_save_figure_creates_png(my_ax, tmp_path):
    fig, ax = my_ax

    path = Figures().save_figure(fig, filename="my_plot", target_dir=tmp_path)

    assert path == tmp_path / "my_plot.png"
    assert path.exists()
    assert path.stat().st_size > 0

def test_save_figure_custom_extension(my_ax, tmp_path):
    fig, ax = my_ax

    path = Figures().save_figure(fig, filename="my_plot", target_dir=tmp_path, extension=".pdf")

    assert path == tmp_path / "my_plot.pdf"
    assert path.exists()