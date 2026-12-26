Answering Boyer, Kuenzel, Lyle and Pellico's existence question for connected well-hued graphs with a₂ = a₁ + j, 4 ≤ j ≤ a₁ − 2
Haobo Ma and Wenlin Zhang (2026). CC BY 4.0.

Build the self-contained manuscript with Tectonic 0.17.0
    tectonic note.tex
Alternatively run pdflatex note.tex twice with the packages in the preamble.

Run the finite examples with Python 3.9 or later and assertions enabled
    python3 check.py

The program constructs all six examples for a = 6, 7 in Theorem 1.
It checks connectivity and computes the chromatic number of every
induced subgraph by minimizing over all independent color classes
containing the least vertex. Since colorability is hereditary, testing
all one-vertex extensions detects maximality. Each line gives the
parameters, the prescribed differences from the third onward, the
number k of available colors and the maximal order with its frequency.
The counts cover 73,728 subsets across the six graphs.

The Lean declaration BoyerWellHuedFirstGap.result linked in the note
establishes connected existence with the prescribed first two values.
Theorem 1 and Corollary 2 give written proofs of the partition criterion
and chromatic interval.
