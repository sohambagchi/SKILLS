# LaTeX is the default build; Typst is the fallback.
#   make / make watch          main.tex -> build/main.pdf
#   make typ / make watch-typ  main.typ -> build/main-typ.pdf
#   make figs                  figs/<name>-figure.typ -> figs/<name>.pdf, for LaTeX
#   make update                sync the older of main.tex/main.typ from the newer
#   make compare [RUNS=n]      update, then time cold builds with both compilers
# MAIN=<name> builds <name>.tex/<name>.typ instead of main.

# Run tools via the flake's dev shell unless we're already inside it.
ifdef IN_NIX_SHELL
RUN :=
else
RUN := nix develop --command
endif

MAIN ?= main
LATEXMK := latexmk -pdf -interaction=nonstopmode -outdir=build
FIGS := $(patsubst figs/%-figure.typ,figs/%.pdf,$(wildcard figs/*-figure.typ))

.PHONY: all watch figs typ watch-typ update compare clean

# Always defer to latexmk/typst: they track inputs by content, and `make update`
# back-dates the converted file, which would fool make's own mtime check.
all: $(FIGS)
	$(RUN) $(LATEXMK) $(MAIN).tex

watch: $(FIGS)
	$(RUN) $(LATEXMK) -pvc -view=none $(MAIN).tex

# The LaTeX build includes the Typst figures as PDFs (see figs/figures.tex).
figs: $(FIGS)

figs/%.pdf: figs/%-figure.typ figs/render.typ style/doc.typ
	$(RUN) typst compile --root . --input fig=$* figs/render.typ $@

typ:
	@mkdir -p build
	$(RUN) typst compile $(MAIN).typ build/$(MAIN)-typ.pdf

watch-typ:
	@mkdir -p build
	$(RUN) typst watch $(MAIN).typ build/$(MAIN)-typ.pdf

# Converts whichever file is newer, then stamps the output with the source's
# mtime so a second `make update` is a no-op.
update:
	@if [ $(MAIN).typ -nt $(MAIN).tex ]; then src=$(MAIN).typ dst=$(MAIN).tex; \
	elif [ $(MAIN).tex -nt $(MAIN).typ ]; then src=$(MAIN).tex dst=$(MAIN).typ; \
	else echo "$(MAIN).tex and $(MAIN).typ already in sync"; exit 0; fi; \
	echo "$$src -> $$dst"; $(RUN) python3 scripts/convert.py $$src $$dst && touch -r $$src $$dst

# One dev-shell entry for all runs, so nix startup isn't counted in the timings.
RUNS ?= 3
compare: update $(FIGS)
	$(RUN) scripts/compare.sh $(RUNS) $(MAIN)

clean:
	rm -rf build
