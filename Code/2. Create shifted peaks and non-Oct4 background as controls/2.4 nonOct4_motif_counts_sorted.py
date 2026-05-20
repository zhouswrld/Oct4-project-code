import csv

input_file = "nonOct4_motif_counts.csv"
output_file = "nonOct4_motif_counts_sorted.csv"

def main():
    with open(input_file, "r", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    if not rows:
        raise ValueError("Input CSV is empty")

    rows.sort(key=lambda x: int(x["peaks_with_motif"]), reverse=True)

    with open(output_file, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "motif",
                "peaks_with_motif",
                "peaks_without_motif",
                "total_peaks",
                "proportion_with_motif"
            ]
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"Done. Wrote: {output_file}")
    print("\nTop motifs by count:")
    for row in rows[:10]:
        print(row["motif"], row["peaks_with_motif"], row["proportion_with_motif"])

if __name__ == "__main__":
    main()
