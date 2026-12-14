# Phase 5b, stage 2 (fifteen random GCF projects)

Frozen before the run: sample draw (seed 20261121), skip list, excerpt-cutting rule, input builder, bundle,
judge prompt (`../judge_prompt_p5b_v1.txt`), merge rule. Hashes are in `STAGE2_PLAN.txt` and `labels/LABELS.sha256`.

Order of events: run (`results/stage2_results.json`), merge flags into 69 issues, blind reading packet (`packet/`),
author labels saved and hashed (`labels/`), then the method key opened (`results/stage2_method_key.json`),
report computed (`results/stage2_report.txt`).

The labels in `labels/` are the author's, from one reader. Two independent reviewers later labelled the same issues (`independent/`, comparison in `results/stage2_independent_comparison.txt`); the labellers disagree widely and no accuracy claim is made. Source PDFs and extracted text are not included.
Known gap: the reference sheets list IATI records without award end dates (issue S014 was labelled Unclear for that reason).
