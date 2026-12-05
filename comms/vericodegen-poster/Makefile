# VeriCodeGen poster. `make` builds both deliverables.
#   poster-24x33.pdf       final trimmed size (24 x 33 in)
#   poster-24x36-print.pdf standard 24 x 36 sheet for the print shop; trim 3 in off the bottom
all: poster-24x33.pdf poster-24x36-print.pdf

poster-body.pdf: poster-body.tex paper-labels.tex figures/outcome-composition.pdf
	pdflatex -interaction=nonstopmode -halt-on-error $<

poster-24x33.pdf: poster-24x33.tex poster-body.pdf
	pdflatex -interaction=nonstopmode -halt-on-error $<

poster-24x36-print.pdf: poster-24x36-print.tex poster-body.pdf
	pdflatex -interaction=nonstopmode -halt-on-error $< && pdflatex -interaction=nonstopmode -halt-on-error $<

# Section/figure numbers from the compiled paper, so cross-refs read like the paper's.
paper-labels.tex: ../vericode-workshop/neurips_2026_vericode_workshop.aux
	grep 'newlabel{[a-z]*:' $< | sed -E 's/^\\newlabel\{([^}]*)\}\{\{([^}]*)\}\{([^}]*)\}.*/\\newlabel{\1}{{\2}{\3}}/' > $@

# Poster-width re-render of Figure 2 (the paper's column width crowds its x labels).
figures/outcome-composition.pdf: make_figs.py
	cd ../vericode-workshop/figures && uv run python ../../vericodegen-poster/make_figs.py && rm -f ../../vericodegen-poster/figures/*.pgf

clean:
	rm -f *.aux *.log *.out

.PHONY: all clean
