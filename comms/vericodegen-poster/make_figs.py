"""Poster-width re-render of figures whose paper (column-width) layout crowds.

Run from comms/vericode-workshop/figures:  uv run python ../../vericodegen-poster/make_figs.py
Reuses the paper's plotting code and data unchanged; only the figure width differs.
"""

from pathlib import Path

from vericode_figures import style
from vericode_figures.paths import data_dir, find_repo_root
from vericode_figures.plots import outcome_composition

POSTER_FIGS = Path(__file__).resolve().parent / "figures"


def wide_figure(width_in: float = 4.6, height_in: float = style.COLUMN_HEIGHT_IN):
    return style.new_figure(width_in=width_in, height_in=height_in)


outcome_composition.new_figure = lambda height_in=style.COLUMN_HEIGHT_IN, **_: wide_figure(
    height_in=height_in
)
outcome_composition.render(data_dir(find_repo_root()), POSTER_FIGS)
