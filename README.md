# SWYNEX Delivery Pipeline (simulated): Set up repository workflow

Task 1 of the SWYNEX DevOps internship. This repository sets up a **branch workflow with a protected release path** and uses a small validation script to check the supplied practice data. All data is synthetic and supplied by SWYNEX.

## Workflow diagram

![Workflow diagram](docs/workflow-diagram.png)

## Branch workflow and protected release path

| Branch | Purpose | Protected |
|--------|---------|-----------|
| `main` | Release branch | Yes |
| `develop` | Integration branch | No |
| `feature/*` | One branch per change | No |

Every change goes `feature/*` -> pull request -> `develop` -> release pull request -> `main`.

`main` is protected by a GitHub ruleset (`protect-main`):
- a pull request is required before merging
- force pushes are blocked
- deleting the branch is blocked

Evidence: `docs/evidence-direct-push-blocked.png` shows a direct push to `main` being rejected with `GH013: Changes must be made through a pull request`.

Required approvals are set to 0 because I am the only contributor, and GitHub does not allow approving your own pull request.

## Inputs and outputs

| File | Role |
|------|------|
| `data/practice-data.csv` | Original supplied input (24 records, 5 fields). Never edited. |
| `data/data-dictionary.csv` | Supplied field descriptions |
| `data/mock-input.json` | Supplied JSON version of the data |
| `output/practice-data-working.csv` | Working copy used for checks |
| `scripts/validate.py` | Validation script (Python standard library only) |
| `output/report-T01.csv`, `report-T03.csv` | Reports written by the script (T02 stops with an error before a report is written) |
| `tests/` | Inputs for the empty-input and constraint-violation tests |
| `validation/validation-template.csv` | Expected result, observed result and evidence for each test |

## How to reproduce

Requires Python 3. No packages to install.

```bash
git clone https://github.com/Eshaal15/SWYNEX-Set-up-repository-workflow.git
cd SWYNEX-Set-up-repository-workflow
python scripts/validate.py output/practice-data-working.csv output/report-T01.csv
python scripts/validate.py tests/empty-input.csv output/report-T02.csv   # stops with an error, no report is written
python scripts/validate.py tests/bad-values.csv output/report-T03.csv
```

The script exits with 0 when every record is valid and 1 when it finds a problem. It never changes or fills in values, it only reports them.

## Validation

| Test | Case | Evidence |
|------|------|----------|
| T01 | Normal input (24 records) | `docs/evidence-T01.png` |
| T02 | Empty input (header only) | `docs/evidence-T02.png` |
| T03 | Constraint violation (bad duration and stage) | `docs/evidence-T03.png` |

Expected and observed results are recorded in `validation/validation-template.csv`.

## Assumptions and decisions

The full list is in `docs/assumptions.md`. In short:
- field rules (allowed stage and status values, a duration between 0 and 600) are my own assumptions based on the supplied data
- missing values are reported, never silently replaced
- the original input is never edited, checks run on a working copy

## Limitations

- Solo project, so there is no second reviewer.
- No automated status checks are required on `main` yet (CI belongs to a later task).
- The GitHub ruleset lives in the repository settings, not in the code, so the screenshot is the evidence for it.
- The field rules are assumptions, not an official specification.