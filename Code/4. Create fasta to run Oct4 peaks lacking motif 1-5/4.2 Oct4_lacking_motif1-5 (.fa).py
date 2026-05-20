input_fasta = "POU5F1_250.fa"
peak_list_file = "Oct4_peaks_without_motif1-5.txt"
output_fasta = "Oct4_without_motif1-5.fa"

with open(peak_list_file) as f:
    keep = set(line.strip() for line in f)

written = 0
write_this = False

with open(input_fasta) as fin, open(output_fasta, "w") as fout:
    for line in fin:
        if line.startswith(">"):
            header = line.strip()[1:]
            write_this = header in keep
            if write_this:
                written += 1
                fout.write(line)
        else:
            if write_this:
                fout.write(line)

print("Sequences written:", written)
print("Wrote:", output_fasta)
