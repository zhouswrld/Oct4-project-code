import csv
import itertools

input_file = "Oct4_motif_table.csv"
output_file = "Oct4_motif_cooccurrence_sorted.csv"


def read_motif_table(csv_path):
    with open(csv_path, "r", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        fieldnames = reader.fieldnames

    if fieldnames is None:
        raise ValueError("Input CSV has no header")

    motif_cols = [col for col in fieldnames if col != "peak_id"]

    return rows, motif_cols


def main():
    rows, motif_cols = read_motif_table(input_file)

    pair_counts = []

    for motif1, motif2 in itertools.combinations(motif_cols, 2):
        count = 0

        for row in rows:
            val1 = row[motif1].strip()
            val2 = row[motif2].strip()

            if val1 == "1" and val2 == "1":
                count += 1

        pair_counts.append({
            "motif_1": motif1,
            "motif_2": motif2,
            "cooccurrence_count": count
        })

    # sort from most common to least common
    pair_counts.sort(key=lambda x: x["cooccurrence_count"], reverse=True)

    with open(output_file, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["motif_1", "motif_2", "cooccurrence_count"]
        )
        writer.writeheader()
        writer.writerows(pair_counts)

    print(f"Done. Wrote: {output_file}")
    print(f"Total motif pairs: {len(pair_counts)}")


if __name__ == "__main__":
    main()
