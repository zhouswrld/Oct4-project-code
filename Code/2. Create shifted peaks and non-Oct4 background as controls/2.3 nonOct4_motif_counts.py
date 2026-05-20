import csv

input_file = "nonOct4_motif_table.csv"
output_file = "nonOct4_motif_counts.csv"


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

    summary_rows = []
    total_peaks = len(rows)

    for motif_col in motif_columns:
        count_present = sum(1 for row in rows if row[motif_col] == "1")
        count_absent = total_peaks - count_present
        proportion_present = count_present / total_peaks

        summary_rows.append({
            "motif": motif_col,
            "peaks_with_motif": count_present,
            "peaks_without_motif": count_absent,
            "total_peaks": total_peaks,
            "proportion_with_motif": proportion_present
        })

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


if __name__ == "__main__":
    main()
