.PHONY: setup data test quick full tables figures manuscript all
setup: ; python3 -m pip install -r requirements.txt
data: ; python3 scripts/get_data.py
test: ; python3 -m pytest -q tests
quick: ; python3 run_all.py --mode quick
full: ; python3 run_all.py --mode full
tables: ; python3 scripts/make_tables.py
figures: ; python3 scripts/make_figures.py results/release figures
manuscript: tables ; python3 scripts/render_manuscript.py && python3 scripts/style_lint.py manuscript/manuscript_rendered.md && python3 scripts/check_numbers.py manuscript/manuscript_rendered.md
all: setup data test quick tables figures manuscript
