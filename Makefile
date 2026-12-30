.PHONY: manuscript clean-manuscript jss-submission clean-jss-submission covering-letter clean-covering-letter arxiv clean-arxiv sync test-tseda real-world-benchmark real-world-comparison real-world-comparison-shell sensitivity-analysis sensitivity-analysis-smoke sensitivity-analysis-rerun process-screening-5 process-screening-smoke reproduce-submission check-submission-size checksums jss-bundle

UPSTREAM := software/tseda
PYTHON_VERSION ?= 3.13
SAMPLE_LENGTH ?= 200
PROCESS_SCREENING_RUNS ?= 100
PROCESS_SCREENING_BATCH ?= 50
PROCESS_SCREENING_SEED ?= validation_seed_stream

manuscript: check-sensitivity-manuscript
	cd paper && latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex

check-sensitivity-manuscript:
	python3 -c "import csv, pathlib; src=pathlib.Path('paper/manuscript.tex').read_text(); rows=list(csv.DictReader(open('results/sensitivity/tau_sensitivity_summary.csv'))); values=[f\"{float(r['observation_scale_explained_variance_percent_mean']):.2f}\\\\%\" for r in rows]+[f\"{float(r['durbin_watson_mean']):.2f}\" for r in rows]+[str(int(r['noise_component_count_median'])) for r in rows]; missing=[v for v in values if v not in src]; assert not missing, f'Manuscript sensitivity values differ from experiment CSV: {missing}'"

clean-manuscript:
	cd paper && rm -f *.aux *.bbl *.blg *.fdb_latexmk *.fls *.log *.out *.synctex.gz

jss-submission: clean-jss-submission
	mkdir -p paper/submission
	cp paper/manuscript.tex paper/submission/manuscript.tex
	cp paper/references.bib paper/submission/references.bib
	cp paper/jss.cls paper/jss.bst paper/jsslogo.jpg paper/submission/
	cp paper/Fig1.png paper/Fig2.png paper/Fig3.pdf paper/coffee_stl_default.png paper/synthetic_stl_tseda_3h_11h_24h.png paper/submission/
	cd paper/submission && latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex

clean-jss-submission:
	mkdir -p paper/submission
	rm -f paper/submission/*.aux paper/submission/*.bbl paper/submission/*.blg \
		paper/submission/*.fdb_latexmk paper/submission/*.fls paper/submission/*.log \
		paper/submission/*.out paper/submission/*.synctex.gz paper/submission/*.spl paper/submission/*.pdf

covering-letter:
	cd paper/covering_letter && latexmk -pdf -interaction=nonstopmode -halt-on-error covering_letter.tex

clean-covering-letter:
	cd paper/covering_letter && rm -f *.aux *.bbl *.blg *.fdb_latexmk *.fls *.log *.out *.synctex.gz *.pdf

clean-arxiv:
	mkdir -p arxiv
	rm -f arxiv/manuscript.aux arxiv/manuscript.bbl arxiv/manuscript.blg \
		arxiv/manuscript.fdb_latexmk arxiv/manuscript.fls arxiv/manuscript.log \
		arxiv/manuscript.out arxiv/manuscript.pdf arxiv/references.bib

arxiv: clean-arxiv
	mkdir -p arxiv/images
	cp paper/references.bib arxiv/references.bib
	cp paper/Fig1.png paper/Fig2.png paper/Fig3.pdf paper/coffee_stl_default.png paper/synthetic_stl_tseda_3h_11h_24h.png arxiv/images/
	printf '\\def\\ARXIVBUILD{1}\n' > arxiv/manuscript.tex.tmp
	perl -0pe 's#\\graphicspath\{\{\\\./\}\}#\\graphicspath{{./images/}}#g; s#\]\{Fig1\.png\}#]{images/Fig1.png}#g; s#\]\{Fig2\.png\}#]{images/Fig2.png}#g; s#\]\{Fig3\.pdf\}#]{images/Fig3.pdf}#g; s#\]\{coffee_stl_default\.png\}#]{images/coffee_stl_default.png}#g; s#\]\{synthetic_stl_tseda_3h_11h_24h\.png\}#]{images/synthetic_stl_tseda_3h_11h_24h.png}#g' paper/manuscript.tex >> arxiv/manuscript.tex.tmp
	mv arxiv/manuscript.tex.tmp arxiv/manuscript.tex
	cd arxiv && \
		pdflatex -jobname=manuscript -interaction=nonstopmode -halt-on-error manuscript.tex && \
		bibtex manuscript && \
		pdflatex -jobname=manuscript -interaction=nonstopmode -halt-on-error manuscript.tex && \
		pdflatex -jobname=manuscript -interaction=nonstopmode -halt-on-error manuscript.tex

sync:
	uv sync --frozen --python $(PYTHON_VERSION)

test-tseda:
	cd $(UPSTREAM) && uv sync --frozen --python $(PYTHON_VERSION) --extra dev
	cd $(UPSTREAM) && PYTHONPATH=src uv run --frozen pytest -q

process-screening-5:
	OUTPUT_DIR=results/process-screening-validation \
	SEED_STREAM=$(PROCESS_SCREENING_SEED) \
	RUNS_PER_CELL=$(PROCESS_SCREENING_RUNS) \
	BATCH_SIZE=$(PROCESS_SCREENING_BATCH) \
	bash $(UPSTREAM)/experiments/run_process_assessment_study.sh

process-screening-smoke:
	OUTPUT_DIR=results/process-screening-smoke \
	SEED_STREAM=validation_seed_stream \
	RUNS_PER_CELL=1 \
	BATCH_SIZE=1 \
	bash $(UPSTREAM)/experiments/run_process_assessment_study.sh

real-world-benchmark:
	bash $(UPSTREAM)/experiments/run_real_world_benchmark.sh

real-world-comparison:
	cd $(UPSTREAM) && uv sync --frozen --python $(PYTHON_VERSION) --extra dev
	cd $(UPSTREAM) && PYTHONPATH=src uv run --frozen pytest -q tests/test_comparison_validation_similar_methods.py
	cd $(UPSTREAM) && PYTHONPATH=src uv run --frozen python experiments/run_real_world_comparison.py

real-world-comparison-shell:
	bash $(UPSTREAM)/experiments/run_real_world_comparison.sh

sensitivity-analysis:
	bash $(UPSTREAM)/experiments/run_sensitivity_analysis.sh --replications 200 --sample-length $(SAMPLE_LENGTH)

sensitivity-analysis-smoke:
	bash $(UPSTREAM)/experiments/run_sensitivity_analysis.sh --smoke --sample-length $(SAMPLE_LENGTH)

sensitivity-analysis-rerun:
	bash $(UPSTREAM)/experiments/rerun_sensitivity_analysis.sh

reproduce-submission:
	bash $(UPSTREAM)/experiments/reproduce_submission.sh --all

check-submission-size:
	python3 scripts/check_submission_size.py

jss-bundle: check-submission-size
	rm -f tseda_jss_replication.zip
	zip -r tseda_jss_replication.zip . \
		-x '.git*' '.venv*' '__pycache__*' '.pytest_cache*' \
		'*__pycache__*' '*.pytest_cache*' \
		'*.aux' '*.log' '*.fdb_latexmk' '*.fls' '*.synctex.gz' \
		'tseda_jss_replication.zip'

checksums:
	sha256sum pyproject.toml uv.lock \
		results/process-screening-validation/environment.json \
		results/process-screening-validation/process_screening_raw.csv \
		results/process-screening-validation/process_screening_confusion.csv \
		results/process-screening-validation/process_screening_rates.csv \
		results/process-screening-validation/process_screening_stratum_rates.csv \
		results/process-screening-validation/process_screening_false_routes.csv \
		results/process-screening-validation/process_screening_decisions.csv \
		results/process-screening-validation/process_screening_stage_rates.csv \
		results/process-screening-validation/process_screening_summary.md \
		> results/process-screening-validation/SHA256SUMS.txt
