import csv

input_file = "Oct4_motif_table.csv"
output_file = "Oct4_peaks_without_motif1-5.txt"

motifs = ["motif1_present", "motif2_present", "motif3_present", "motif4_present", "motif5_present"]

with open(input_file, "r", newline="") as f:
    reader = csv.DictReader(f)
    peak_ids = []
    total = 0
    for row in reader:
        total += 1
        if all(row[m] == "0" for m in motifs):
            peak_ids.append(row["peak_id"])

with open(output_file, "w") as f:
    for peak in peak_ids:
        f.write(peak + "\n")

print("Total peaks:", total)
print("Peaks without motif1-5:", len(peak_ids))
print("Wrote:", output_file)
