.PHONY: manuscript clean-manuscript covering-letter clean-covering-letter arxiv clean-arxiv sync test-tseda real-world-benchmark real-world-comparison real-world-comparison-shell sensitivity-analysis sensitivity-analysis-smoke sensitivity-analysis-rerun process-screening-5 process-screening-smoke reproduce-submission check-submission-size

UPSTREAM := software/tseda
SAMPLE_LENGTH ?= 200
PROCESS_SCREENING_RUNS ?= 100
PROCESS_SCREENING_BATCH ?= 50
PROCESS_SCREENING_SEED ?= validation_seed_stream

manuscript:
	cd paper && latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex

clean-manuscript:
	cd paper && rm -f *.aux *.bbl *.blg *.fdb_latexmk *.fls *.log *.out *.synctex.gz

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
	cp images/worked_proceed_stop.png images/process_decision_workflow.png images/operational_context_simple.pdf arxiv/images/
	printf '\\def\\ARXIVBUILD{1}\n' > arxiv/manuscript.tex.tmp
	perl -0pe 's|\\graphicspath\{\{\\\.\./images/\}\}|\\graphicspath{{images/}}|g; s|\.\./images/|images/|g' paper/manuscript.tex >> arxiv/manuscript.tex.tmp
	mv arxiv/manuscript.tex.tmp arxiv/manuscript.tex
	cd arxiv && \
		pdflatex -jobname=manuscript -interaction=nonstopmode -halt-on-error manuscript.tex && \
		bibtex manuscript && \
		pdflatex -jobname=manuscript -interaction=nonstopmode -halt-on-error manuscript.tex && \
		pdflatex -jobname=manuscript -interaction=nonstopmode -halt-on-error manuscript.tex

sync:
	uv sync --frozen

test-tseda:
	cd $(UPSTREAM) && uv sync --frozen --python 3.13 --extra dev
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
	bash software/tseda/experiments/run_real_world_benchmark.sh

real-world-comparison:
	cd software/tseda && uv sync --frozen --python 3.13 --extra dev
	cd software/tseda && PYTHONPATH=src uv run --frozen pytest -q tests/test_comparison_validation_similar_methods.py
	cd software/tseda && PYTHONPATH=src uv run --frozen python experiments/run_real_world_comparison.py

real-world-comparison-shell:
	bash software/tseda/experiments/run_real_world_comparison.sh

sensitivity-analysis:
	bash software/tseda/experiments/run_sensitivity_analysis.sh --replications 200 --sample-length $(SAMPLE_LENGTH)

sensitivity-analysis-smoke:
	bash software/tseda/experiments/run_sensitivity_analysis.sh --smoke --sample-length $(SAMPLE_LENGTH)

sensitivity-analysis-rerun:
	bash software/tseda/experiments/rerun_sensitivity_analysis.sh

reproduce-submission:
	bash software/tseda/experiments/reproduce_submission.sh --all

check-submission-size:
	python3 scripts/check_submission_size.py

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
