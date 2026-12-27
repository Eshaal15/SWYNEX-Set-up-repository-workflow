import csv
import re
import sys

REQUIRED = ["run_id", "stage", "status", "duration_seconds", "version"]
STAGES = {"received", "processing", "shipped", "complete"}
STATUSES = {"pending", "open", "closed"}
RUN_ID = re.compile(r"^RUN-\d{4}$")
VERSION = re.compile(r"^Version \d+$")


def check_row(row, seen_ids):
    errors = []
    for field in REQUIRED:
        value = row.get(field)
        if value is None or value.strip() == "":
            errors.append(f"{field} is missing")
    if errors:
        return errors

    if not RUN_ID.match(row["run_id"]):
        errors.append("run_id must look like RUN-0001")
    if row["run_id"] in seen_ids:
        errors.append("run_id is duplicated")
    seen_ids.add(row["run_id"])

    if row["stage"] not in STAGES:
        errors.append(f"stage '{row['stage']}' is not allowed")
    if row["status"] not in STATUSES:
        errors.append(f"status '{row['status']}' is not allowed")

    try:
        duration = int(row["duration_seconds"])
    except ValueError:
        errors.append("duration_seconds must be a whole number")
    else:
        if not 0 <= duration <= 600:
            errors.append("duration_seconds must be between 0 and 600")

    if not VERSION.match(row["version"]):
        errors.append("version must look like 'Version 1'")
    return errors


def main():
    if len(sys.argv) != 3:
        print("Usage: python scripts/validate.py <input.csv> <report.csv>")
        return 2
    in_path, out_path = sys.argv[1], sys.argv[2]

    try:
        f = open(in_path, newline="", encoding="utf-8-sig")
    except FileNotFoundError:
        print(f"ERROR: input file not found: {in_path}")
        return 1

    with f:
        reader = csv.DictReader(f)
        missing_columns = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing_columns:
            print(f"ERROR: missing columns: {', '.join(missing_columns)}")
            return 1
        rows = list(reader)

    if not rows:
        print("ERROR: no data rows found in the input file")
        return 1

    seen_ids = set()
    results = []
    for row in rows:
        errors = check_row(row, seen_ids)
        results.append((row.get("run_id", ""), "valid" if not errors else "invalid", "; ".join(errors)))

    with open(out_path, "w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        writer.writerow(["run_id", "result", "errors"])
        writer.writerows(results)

    bad = [r for r in results if r[1] == "invalid"]
    for run_id, _, errors in bad:
        print(f"INVALID {run_id}: {errors}")
    print(f"Checked {len(results)} records: {len(results) - len(bad)} valid, {len(bad)} invalid")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())