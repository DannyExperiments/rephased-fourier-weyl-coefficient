# A compactly supported Fourier–Weyl coefficient outside the Fourier algebra

[![Repository verification](https://github.com/DannyExperiments/rephased-fourier-weyl-coefficient/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/rephased-fourier-weyl-coefficient/actions/workflows/verify.yml) [![Exact diagnostic](https://github.com/DannyExperiments/rephased-fourier-weyl-coefficient/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/rephased-fourier-weyl-coefficient/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/rephased-fourier-weyl-coefficient/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/rephased-fourier-weyl-coefficient/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/rephased-fourier-weyl-coefficient/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/rephased-fourier-weyl-coefficient/actions/workflows/pdf.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24666131-blue)](https://doi.org/10.5281/zenodo.24666131)

Can compact support of a trace-class coefficient force an integrable symplectic transform for every admitted multiplier? A continuous even change of phase gives a rank-one counterexample on the circle times the integers.

[Paper (PDF)](paper/main.pdf) · [Proof](proof/PROOF.md) · [Original question](https://doi.org/10.1007/s00041-024-10140-9) · [Literature audit](audits/LITERATURE.md)

## Explore the proof in 3D

![Illustrated mathematical example](figures/guide.gif)

[Download the interactive guide](figures/guide.html) and open it locally to rotate the example.

Nonzero coefficients appear in separated bands. Their magnitudes decrease as their number grows. Each positive band and its reflection still have total absolute mass one.

## Verification

The partial Lean check covers disjointness of all positive-frequency blocks. [Replay instructions](REPRODUCIBILITY.md) · [Mathematical review](audits/REFEREE.md) · [AI disclosure](AI_DISCLOSURE.md)
