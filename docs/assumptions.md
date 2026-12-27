# Assumptions and decisions

All data in this repository is **synthetic practice data** supplied by SWYNEX. It contains no personal information and no credentials.

## Inputs

| File | Purpose |
|------|---------|
| `data/practice-data.csv` | Original supplied input (24 records, 5 fields). Never edited. |
| `data/data-dictionary.csv` | Supplied field descriptions. |
| `data/mock-input.json` | Supplied JSON version of the same records. |
| `output/practice-data-working.csv` | Working copy used for checks. |

## Field rules (my assumptions, based on the data dictionary and the supplied values)

| Field | Rule |
|-------|------|
| run_id | Required text. Format `RUN-` followed by 4 digits. Must be unique. Kept as text. |
| stage | Required. One of: received, processing, shipped, complete. |
| status | Required. One of: pending, open, closed. |
| duration_seconds | Required whole number from 0 to 600. |
| version | Required text such as `Version 1`. Kept as text. |

The allowed values for stage and status are the ones that appear in the supplied file. The 0 to 600 range for duration is my assumption (the supplied values are between 6 and 94).

## Decisions

- **Branch model:** `feature/*` goes by pull request into `develop`, then by pull request into `main`.
- **Protected release path:** `main` is protected by a GitHub ruleset. It blocks direct pushes, force pushes and deletion. Changes need a pull request.
- **Approvals set to 0:** I am the only contributor and GitHub does not allow approving your own pull request.
- **Missing values** are never silently replaced. They are reported as errors.
- **Original input is never edited.** Checks run on the working copy.

## Limitations

- Solo project, so there is no second reviewer.
- No automated status checks are required yet (CI belongs to a later task).
- The rules above are assumptions, not an official specification.