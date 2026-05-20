import csv

input_file = "Oct4_motif_table.csv"
output_file = "Oct4_motif_cooccurrence.csv"

# Read table
with open(input_file, "r") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

# Get motif columns
motif_cols = [col for col in reader.fieldnames if col != "peak_id"]

# Count co-occurrence
results = []
for i, motif1 in enumerate(motif_cols):
    for motif2 in motif_cols[i:]:
        both = 0
        motif1_only = 0
        motif2_only = 0
        neither = 0

        for row in rows:
            m1 = int(row[motif1])
            m2 = int(row[motif2])

            if m1 == 1 and m2 == 1:
                both += 1
            elif m1 == 1 and m2 == 0:
                motif1_only += 1
            elif m1 == 0 and m2 == 1:
                motif2_only += 1
            else:
                neither += 1

        results.append({
            "motif1": motif1,
            "motif2": motif2,
            "both_present": both,
            "motif1_only": motif1_only,
            "motif2_only": motif2_only,
            "neither_present": neither
        })

# Write output
with open(output_file, "w", newline="") as f:
    fieldnames = [
        "motif1", "motif2", "both_present",
        "motif1_only", "motif2_only", "neither_present"
    ]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

print(f"Done. Wrote: {output_file}")
