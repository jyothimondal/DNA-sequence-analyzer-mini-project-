from Bio.Seq import Seq 
from collections import Counter

dna_input = input("Give the DNA sequence:").upper()

valid_nucleotides = ("A","T","G","C")

if not all (base in valid_nucleotides for base in dna_input):
    print("\nInvalid sequence.")
    print("\nPlease enter a valid DNA sequence")
    exit()

dna = Seq(dna_input)

print("\n ---DNA Sequence Analyzer---")
print(f"\n The Dna sequence: {dna}")
print(f"\n The length of the DNA sequence: {len(dna)}")

nucleotide_count = Counter(dna)

print("\n Nucleotide counts:")
print(f"A: {nucleotide_count['A']}")
print(f"T: {nucleotide_count['T']}")
print(f"G: {nucleotide_count['G']}")
print(f"C: {nucleotide_count['C']}")

gc_count = nucleotide_count['G'] + nucleotide_count['C']
gc_content = (gc_count/len(dna)) *100 

print(f"\n GC Content: {gc_content:.2f}%")

rna = dna.transcribe()
print(f"\n RNA transcription: {rna}")

trimmed_rna = rna[:len(rna) - (len(rna)% 3 )]

protein = trimmed_rna.translate()

print(f"\n Protein sequence: {protein}") 

print("\n --END OF THE ANALYSIS--")

