"""House plotting style.

Set it once here and import it everywhere. Every figure in this repo
should look like it came from the same document.

    - matplotlib rcParams: figure size, dpi, font, grid
    - mean_with_stderr(ax, x, runs, label) -- plot mean plus a shaded
      +/- 1 s.e. band. Use this instead of plotting bare means; most of
      the comparisons in this book are close enough that the band is the
      difference between a conclusion and a coincidence.
    - save(fig, name) -> assets/name.png at consistent dpi
"""

# TODO
