import csv

oct4_file = "Oct4_motif_counts_sorted.csv"
nonoct4_file = "nonOct4_motif_counts_sorted.csv"
output_file = "Oct4_vs_nonOct4_all_motifs_frequency_sorted.csv"


def read_counts(path):
    data = {}
    with open(path, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            motif = row["motif"]
            data[motif] = {
                "peaks_with_motif": int(row["peaks_with_motif"]),
                "peaks_without_motif": int(row["peaks_without_motif"]),
                "total_peaks": int(row["total_peaks"]),
                "proportion_with_motif": float(row["proportion_with_motif"]),
            }
    return data


def main():
    oct4 = read_counts(oct4_file)
    nonoct4 = read_counts(nonoct4_file)

    motifs = sorted(oct4.keys())

    rows = []
    for motif in motifs:
        o = oct4[motif]
        n = nonoct4.get(
            motif,
            {
                "peaks_with_motif": 0,
                "peaks_without_motif": 0,
                "total_peaks": 0,
                "proportion_with_motif": 0.0,
            },
        )

        rows.append({
            "motif": motif,
            "oct4_peaks_with_motif": o["peaks_with_motif"],
            "oct4_total_peaks": o["total_peaks"],
            "oct4_proportion": o["proportion_with_motif"],
            "nonoct4_peaks_with_motif": n["peaks_with_motif"],
            "nonoct4_total_peaks": n["total_peaks"],
            "nonoct4_proportion": n["proportion_with_motif"],
            "difference_in_proportion": o["proportion_with_motif"] - n["proportion_with_motif"],
        })

    rows.sort(key=lambda x: x["oct4_peaks_with_motif"], reverse=True)

    with open(output_file, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "motif",
                "oct4_peaks_with_motif",
                "oct4_total_peaks",
                "oct4_proportion",
                "nonoct4_peaks_with_motif",
                "nonoct4_total_peaks",
                "nonoct4_proportion",
                "difference_in_proportion",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"Done. Wrote: {output_file}")


if __name__ == "__main__":
    main()
