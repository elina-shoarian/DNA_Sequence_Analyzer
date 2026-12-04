# DNA Sequence Analyzer

A beginner Python project for analyzing DNA sequences and performing basic sequence operations.

## Overview

DNA Sequence Analyzer is a simple command-line program that takes a DNA template strand in the 5′ to 3′ direction and performs basic sequence analysis.

It was developed as a learning project to practice Python programming through a biology-related application.

## Features

- Accepts DNA sequences in uppercase or lowercase.
- Validates DNA sequences and rejects invalid characters.
- Calculates DNA sequence length.
- Counts individual nucleotides (A, T, C, and G).
- Calculates GC content as a percentage.
- Generates the complementary DNA strand.
- Generates the reverse complementary DNA strand.
- Produces the corresponding RNA sequence.

## Technologies

- Python 3

## How to Run

1. Make sure Python 3 is installed.
2. Download or clone this repository.
3. Open a terminal in the project directory.
4. Run:

```bash
python dna_analyzer.py
```

5. Enter a DNA template strand when prompted.

## Example

**Input:**

```text
ATGCGCTA
```

**Output:**

```text
Valid DNA sequence!
DNA sequence: ATGCGCTA
DNA length: 8
Adenine (A): 2
Thymine (T): 1
Cytosine (C): 2
Guanine (G): 3
GC Content: 62.50%
DNA complement: TACGCGAT
Reverse Complement: TAGCGCAT
RNA Sequence: UAGCGCAU
```

## Learning Objectives

This project explores fundamental Python concepts, including:

- Variables and data types
- Conditional statements
- For loops
- String methods and manipulation
- Sequence validation
- Basic DNA sequence analysis

## Project Status

Beginner-level educational project. Further improvements and features may be added as I continue learning Python and bioinformatics.
