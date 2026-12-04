# =========================================
# DNA SEQUENCE ANALYZER
# Input: DNA Template Strand (5' to 3')
# ==========================================

print("DNA Sequence Analyzer")
print("This program analyzes a DNA template strand.")
print("The input sequence must contain only A, T, C, and G (uppercase or lowercase).")
print("The template strand is provided in the 5' to 3' direction.")
# DNA Template Strand
print()
dna_sequence = input("Enter your DNA template strand (from 5' to 3'): ")
dna_sequence = dna_sequence.upper()
dna_sequence = dna_sequence.strip()
if dna_sequence == "":
    print("Error: DNA sequence cannot be empty")
# DNA Sequence Validation
else:
    valid_bases = "ATGC"
    is_valid = True
    for nucleotide in dna_sequence:
        if nucleotide not in valid_bases:
            is_valid = False
            break
    if is_valid:
        print("Valid DNA sequence!")
    # DNA calculations 
        print(f"DNA sequence: {dna_sequence}")
        print(f"DNA length: {len(dna_sequence)}")
        print(f"Adenine (A): {dna_sequence.count('A')}")
        print(f"Thymine (T): {dna_sequence.count('T')}")
        print(f"Cytosine (C): {dna_sequence.count('C')}")
        print(f"Guanine (G): {dna_sequence.count('G')}")
        gc_count = dna_sequence.count("G") + dna_sequence.count("C")
        gc_content = gc_count / len(dna_sequence) * 100
        print(f"GC Content: {gc_content:.2f}%")
        complement = dna_sequence.translate(str.maketrans("ATGC", "TACG"))
        print(f"DNA complement: {complement}")
        reverse_complement = complement[::-1]
        print(f"Reverse Complement: {reverse_complement}")
        rna_sequence = reverse_complement.replace("T", "U")
        print(f"RNA Sequence: {rna_sequence}")
    else:
        print("Error: Invalid DNA sequence")