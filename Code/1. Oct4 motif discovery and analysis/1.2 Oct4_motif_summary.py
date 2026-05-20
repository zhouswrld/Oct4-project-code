import csv

input_file = "Oct4_motif_table.csv"
output_file = "Oct4_motif_summary.csv"

with open(input_file, "r", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

# Total number of peaks
total_peaks = len(rows)

# Find all motif columns
motif_columns = [col for col in reader.fieldnames if col != "peak_id"]

summary_rows = []

for motif_col in motif_columns:
    count_present = sum(int(row[motif_col]) for row in rows)
    percent_present = (count_present / total_peaks) * 100 if total_peaks > 0 else 0

    summary_rows.append({
        "motif": motif_col,
        "peaks_with_motif": count_present,
        "percent_of_peaks": round(percent_present, 2)
    })

# Optional: sort from most common motif to least common
summary_rows.sort(key=lambda x: x["peaks_with_motif"], reverse=True)

with open(output_file, "w", newline="") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["motif", "peaks_with_motif", "percent_of_peaks"]
    )
    writer.writeheader()
    writer.writerows(summary_rows)

print(f"Done. Wrote: {output_file}")
print(f"Total peaks: {total_peaks}")
