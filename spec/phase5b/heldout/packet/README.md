# Held-out test: blind reading packet (133 issues, 29 projects)

Built on 18 December 2026 by `tools/phase5b/build_heldout_packet.py` from `../results/heldout_issues_merged.json` (SHA-256 in `../results/RESULTS.sha256`). Issue order is shuffled with seed 20261218; ids are H001 to H133. The packet does not say which method raised an issue.

- `heldout_reading_packet.csv`: one row per issue, with a "where to look" hint and two empty columns for the label and a one-line reason.
- `heldout_reference_sheets.md`: the fund's IATI records for the 29 projects.
- Labelling guide: `../../../phase7/LABELLING_GUIDE_v2.md` (version 2, rule 9).

Labels will be given by the author alone and reported as **author labels, not independent**. They are saved and hashed before the method key is opened. The shuffle is reproducible from the seed, so the key could be rebuilt by running the script; the labeller does not do that before labelling.
