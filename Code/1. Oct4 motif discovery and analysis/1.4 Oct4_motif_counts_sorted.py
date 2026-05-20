import csv

input_file = "Oct4_motif_table.csv"
output_file = "Oct4_motif_counts_sorted.csv"


def main():
    with open(input_file, "r", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    if not rows:
        raise ValueError("Input CSV is empty")

    fieldnames = reader.fieldnames
    if fieldnames is None:
        raise ValueError("No header found in input CSV")

    motif_columns = [col for col in fieldnames if col != "peak_id"]
    total_peaks = len(rows)

    summary_rows = []
    for motif_col in motif_columns:
        count_present = sum(1 for row in rows if row[motif_col] == "1")
        summary_rows.append({
            "motif": motif_col,
            "peaks_with_motif": count_present,
            "peaks_without_motif": total_peaks - count_present,
            "total_peaks": total_peaks,
            "proportion_with_motif": round(count_present / total_peaks, 4)
        })

    summary_rows.sort(key=lambda x: x["peaks_with_motif"], reverse=True)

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
        writer.writerows(summary_rows)

    print(f"Done. Wrote: {output_file}")
    print("\nTop motifs by count:")
    for row in summary_rows[:10]:
        print(row["motif"], row["peaks_with_motif"], row["proportion_with_motif"])


if __name__ == "__main__":
    main()
