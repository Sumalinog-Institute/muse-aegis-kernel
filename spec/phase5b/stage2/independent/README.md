# Independent labels for the Phase 5b stage 2 issues (Phase 7)

Two independent reviewers, A and B, labelled the same 69 issues (S001 to S069) that the author labelled, after the
author's labels had been saved and hashed (`../labels/LABELS.sha256`). They were paid by the author personally,
worked separately, and did not see the method key or each other's or the author's labels. Their instructions are in
`spec/phase7/` (labelling guide and reviewer instructions). Reviewers are not named here.

| File | What it is |
|---|---|
| `reviewer_A_file1_labels.csv` | Reviewer A, first file (a partly filled sample; one label, S033, blank) |
| `reviewer_A_file2_labels.csv` | Reviewer A, second file (every label filled, most reasons and places checked blank) |
| `reviewer_A_file3_labels.csv` | Reviewer A, third file, used for the results: filled in more reasons and places checked, and changed two labels (S048 and S061, Not supported to Supported) |
| `reviewer_B_labels.csv` | Reviewer B, labels only. Four labels (S038, S047, S051, S052) differed from the standard wording only in capitals or spacing and were normalised |
| `reviewer_A_file3_with_reasons.csv` | Reviewer A, third file, as returned, with reasons and places checked (reason blank on 47 of 69 rows) |
| `reviewer_B_as_received_with_reasons.csv` | Reviewer B, as returned, with reasons and places checked (reason blank on 37 of 69 rows) |
| `FINGERPRINTS.sha256` | SHA-256 of the files above |
| `ORIGINAL_WORKBOOKS.md` | SHA-256 of the four workbooks as returned, which are not published |

The comparison is `../results/stage2_independent_comparison.txt`, produced by `tools/phase7/compare_labels.py` with the
author's labels, reviewer A's third file and reviewer B's labels. Reviewer A's two earlier files give nearly the same
results (32 and 33 of 68 judge issues supported, against 35 for the third file).

## Reading these files

- The three labellers agreed on only 20 of 69 issues. Each labeller is reported separately; no single accuracy figure
  and no majority label is reported. The script prints a "reviewer majority" in which ties go to the author, so it is
  not independent and is not used in the paper.
- On six rows (S002, S003, S044, S045, S061, S068) the written reason says that the two documents differ or do not
  match, which is what the issue says, while the label is Not supported or Unclear. The reviewers were not asked about
  these rows, and the author's own labels were made before the written guide existed.
- The label direction is easy to misread: Supported means the issue's claim is true, including when the claim is that
  two documents differ.
