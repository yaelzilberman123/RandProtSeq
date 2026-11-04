Random Protein Sequence Generator

A Python script developed for protein design research. The script generates random amino acid sequences tailored to specific percentage compositions and a fixed length, and automatically saves them in a standard FASTA format.
Features and Parameters

Sequence Length: Fixed at 150 amino acids.
Starting Residue: Every sequence strictly begins with Methionine (M).

Composition Breakdown by Groups:
Hydrophobic / Non-polar (50%): A, V, L, I, P, F, M, W, G, C (adjusted for the initial M).
Polar (30%): N, Q, S, T, Y.
Positive (10%): K, R, H.
Negative (10%): D, E.

Validation and Quality Control
The script runs automated checks for every sequence before writing it to the file:
Length Verification: Confirms the sequence is exactly 150 characters long.
Character Validity Check: Uses Python sets and the all() function to verify that every amino acid in the sequence belongs strictly to the authorized alphabet.
Quota Matching: Ensures precise adherence to the pre-calculated amino acid counts.


Output Format
The sequences are automatically saved to Out_RandProtSeq.txt in FASTA format:
>Rand_Prot1
MDSFEDRLDYKEEIIDTRQQKRTRWQDDEWDHKENHFKYQPFFDKHGEEHHYWQNPNKFFIFSLST...
>Rand_Prot2
MDRHHRHIHDNWYLQHSMRRWRKDEEETYHSEDDHYNEDWAKEDPIQKEMMPAPEYTFQP