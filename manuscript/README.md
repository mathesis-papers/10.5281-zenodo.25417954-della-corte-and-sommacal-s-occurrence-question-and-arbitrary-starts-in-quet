# Della Corte and Sommacal’s occurrence question and arbitrary starts in Quet’s divisibility-count sequence

`note.tex` is the complete LaTeX source, including its bibliography. Build with
Tectonic 0.17.0 (`tectonic note.tex`) or run `pdflatex note.tex` twice. The note
is by Haobo Ma and Wenlin Zhang, licensed CC BY 4.0.

`python3 verify.py` compares the first 1,000 terms of A124056 using a direct
recurrence and divisor enumeration. It checks the zero-start shift through
index 1,000 and compares both recurrence implementations through index 200
for 155 positive initial lists. To compare all 10,000 computed terms with the
[OEIS b-file](https://oeis.org/A124056/b124056.txt), download that file and run
`python3 verify.py --oeis-b-file b124056.txt`.

The note gives written proofs of occurrence, the arbitrary-start theorem,
and the zero-start shift.
`source_specification` and `full_positive_occurrence` in the
[Lean recurrence module](https://github.com/the-omega-institute/trureturing/blob/2d36357927d1d19934b649ad58ed6e28bddf58e2/D5/S3/Arith/Recurrence/A124056Occurrence.lean)
state the exact one-based recurrence and its all-positive-integer occurrence
theorem for the initial value 1. The checker tests finite prefixes.
