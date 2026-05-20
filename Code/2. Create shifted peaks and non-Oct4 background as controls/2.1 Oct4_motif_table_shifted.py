import csv
import os
import re

fasta_file = "POU5F1_250_shifted_plus250_clean.fa"
memechip_folder = "POU5F1_shifted_memechip_clean"
output_file = "Oct4_motif_table_shifted.csv"


def read_peak_ids_from_fasta(fasta_path):
    peak_ids = []
    with open(fasta_path, "r") as f:
        for line in f:
            if line.startswith(">"):
                peak_id = line.strip()[1:]
                peak_ids.append(peak_id)
    return peak_ids


def read_motif_peak_ids_from_fimo(fimo_path):
    with open(fimo_path, "r") as f:
        data_lines = [
            line for line in f
            if not line.startswith("#") and line.strip()
        ]

    # No non-comment content = no motif hits
    if not data_lines:
        return set()

    reader = csv.DictReader(data_lines, delimiter="\t")

    if reader.fieldnames is None:
        return set()

    if "sequence_name" not in reader.fieldnames:
        raise ValueError(
            f"{fimo_path} does not contain 'sequence_name'. "
            f"Columns found: {reader.fieldnames}"
        )

    return {row["sequence_name"] for row in reader}


def natural_sort_key(text):
    return [int(c) if c.isdigit() else c for c in re.split(r"(\d+)", text)]


def find_fimo_folders(base_folder):
    folders = []
    for name in os.listdir(base_folder):
        full_path = os.path.join(base_folder, name)
        if os.path.isdir(full_path) and name.startswith("fimo_out_"):
            folders.append(name)
    folders.sort(key=natural_sort_key)
    return folders


def main():
    all_peaks = read_peak_ids_from_fasta(fasta_file)
    fimo_folders = find_fimo_folders(memechip_folder)

    # Start table with peak_id column
    rows = []
    for peak in all_peaks:
        rows.append({"peak_id": peak})

    # Add one motif column per fimo folder
    for folder_name in fimo_folders:
        match = re.search(r"fimo_out_(\d+)", folder_name)
        motif_number = match.group(1) if match else folder_name
        motif_col = f"motif{motif_number}_present"

        fimo_path = os.path.join(memechip_folder, folder_name, "fimo.tsv")

        if not os.path.exists(fimo_path):
            print(f"Skipping {folder_name}: no fimo.tsv found")
            continue

        motif_peaks = read_motif_peak_ids_from_fimo(fimo_path)

        for row in rows:
            row[motif_col] = 1 if row["peak_id"] in motif_peaks else 0

        print(f"Added {motif_col} from {folder_name}")

    # Work out final column order
    fieldnames = ["peak_id"]
    for folder_name in fimo_folders:
        match = re.search(r"fimo_out_(\d+)", folder_name)
        motif_number = match.group(1) if match else folder_name
        fieldnames.append(f"motif{motif_number}_present")

    # Write final CSV
    with open(output_file, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nDone. Wrote: {output_file}")
    print(f"Total peaks: {len(all_peaks)}")
    print(f"Total motif columns added: {len(fieldnames) - 1}")


if __name__ == "__main__":
    main()
