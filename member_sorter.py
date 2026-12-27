import csv
import sys


def read_members(path):
    """Read (name, batch_year) pairs from a CSV with those two headers."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not {"name", "batch_year"} <= set(reader.fieldnames or []):
            sys.exit("CSV must have the headers: name,batch_year")
        members = []
        for row in reader:
            name = (row["name"] or "").strip()
            year = (row["batch_year"] or "").strip()
            if name:  # skip rows without a name
                members.append((name, year or "Unknown"))
    return members


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "members.csv"
    try:
        members = read_members(path)
    except FileNotFoundError:
        sys.exit(f"File not found: {path}")

    # Sort by name (ignoring case), then by batch year
    members.sort(key=lambda m: (m[0].lower(), m[1]))

    for number, (name, year) in enumerate(members, start=1):
        print(f"{number}. {name} - Batch {year}")


if __name__ == "__main__":
    main()
