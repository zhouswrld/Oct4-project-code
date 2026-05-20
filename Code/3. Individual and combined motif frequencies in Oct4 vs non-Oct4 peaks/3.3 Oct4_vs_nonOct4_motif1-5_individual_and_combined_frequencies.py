import csv

foreground_file = "Oct4_motif_table.csv"
background_file = "nonOct4_motif_table.csv"
output_file = "Oct4_vs_nonOct4_motif1-5_comparison.csv"

motifs_of_interest = [
    "motif1_present",
    "motif2_present",
    "motif3_present",
    "motif4_present",
    "motif5_present",
]


def read_csv(path):
    with open(path, "r", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def summarise_single_motif(rows, motif_col):
    total = len(rows)
    count_present = sum(1 for row in rows if row[motif_col] == "1")
    proportion = count_present / total if total else 0
    return count_present, total, proportion


def summarise_combined(rows, motif_cols):
    total = len(rows)
    count_present = 0
    for row in rows:
        if any(row[motif] == "1" for motif in motif_cols):
            count_present += 1
    proportion = count_present / total if total else 0
    return count_present, total, proportion


def main():
    fg_rows = read_csv(foreground_file)
    bg_rows = read_csv(background_file)

    output_rows = []

    for motif in motifs_of_interest:
        fg_count, fg_total, fg_prop = summarise_single_motif(fg_rows, motif)
        bg_count, bg_total, bg_prop = summarise_single_motif(bg_rows, motif)

        output_rows.append({
            "motif_or_group": motif,
            "foreground_count": fg_count,
            "foreground_total": fg_total,
            "foreground_proportion": fg_prop,
            "background_count": bg_count,
            "background_total": bg_total,
            "background_proportion": bg_prop,
        })

    fg_comb_count, fg_comb_total, fg_comb_prop = summarise_combined(fg_rows, motifs_of_interest)
    bg_comb_count, bg_comb_total, bg_comb_prop = summarise_combined(bg_rows, motifs_of_interest)

    output_rows.append({
        "motif_or_group": "combined_motif1_2_3_4_5",
        "foreground_count": fg_comb_count,
        "foreground_total": fg_comb_total,
        "foreground_proportion": fg_comb_prop,
        "background_count": bg_comb_count,
        "background_total": bg_comb_total,
        "background_proportion": bg_comb_prop,
    })

    with open(output_file, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "motif_or_group",
                "foreground_count",
                "foreground_total",
                "foreground_proportion",
                "background_count",
                "background_total",
                "background_proportion",
            ],
        )
        writer.writeheader()
        writer.writerows(output_rows)

    print(f"Done. Wrote: {output_file}")


if __name__ == "__main__":
    main()
