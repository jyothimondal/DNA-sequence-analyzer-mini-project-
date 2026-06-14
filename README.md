# DNA Sequence Analyzer

## Overview

DNA Sequence Analyzer is a Python-based bioinformatics project that analyzes short DNA sequences and performs several biological operations automatically.

The program can:

* Count nucleotides
* Calculate GC content
* Validate DNA sequences
* Transcribe DNA into RNA
* Translate RNA into amino acid or protein sequences

This project is useful for learning:

* Python programming
* Bioinformatics basics
* DNA/RNA sequence processing
* Biological data analysis

---

# Features

## Nucleotide Counting

Counts the number of:

* Adenine (A)
* Thymine (T)
* Guanine (G)
* Cytosine (C)

---

## GC Content Calculation

Calculates the percentage of Guanine and Cytosine in the sequence.

Formula:

GC Content = ((G + C) / Total Bases) × 100

---

## DNA Validation

Checks whether the DNA sequence contains only valid nucleotides:

* A
* T
* G
* C

---

## DNA to RNA Transcription

Converts DNA into RNA by replacing:

T → U

Example:

DNA:
ATGC

RNA:
AUGC

---

## RNA to Protein Translation

Translates RNA codons into amino acids using the standard genetic codon table.

Example:

AUG → Methionine (M)

---

# Technologies Used

* Python 3
* BioPython
* NumPy (installed automatically with BioPython)

---

# Installation

## Clone the repository

```bash
git clone https://github.com/yourusername/DNA-Sequence-Analyzer.git
```

## Move into the project folder

```bash
cd DNA-Sequence-Analyzer
```

## Install dependencies

```bash
py -m pip install biopython
```

---

# Running the Program

Run the program using:

```bash
py main.py
```

---

# Example Input

```text
ATGCGATACGCTTGA
```

---

# Example Output

```text
Sequence Length: 15

Nucleotide Count:
A: 4
T: 4
G: 4
C: 3

GC Content: 46.67%

RNA Transcript:
AUGCGAUACGCUUGA

Protein Sequence:
MRYA
```

---

# Project Structure

```text
DNA-Sequence-Analyzer/
│
├── main.py
├── README.md
├── requirements.txt
└── sample_sequences.txt
```

---

# Future Improvements

Possible upgrades:

* FASTA file support
* Mutation detection
* Reverse complement generation
* GUI version using Tkinter
* Web version using Flask
* Sequence alignment
* DNA visualization
