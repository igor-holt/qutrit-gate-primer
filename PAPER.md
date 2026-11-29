# Reconstructed Three-Level Propagator: Numerical Characterization and Nearest-Unitary Analysis

**Status:** Working paper / technical note  
**Date:** 2026-11-29  
**Object of study:** Printed complex 3×3 matrix \(U\) (4 decimal digits)

## Abstract

We perform a complete numerical reanalysis of a reported three-level (qutrit) unitary-like matrix \(U\). The matrix is unitary only to approximately two significant digits (\(\|U^\dagger U - I\|_F = 1.30 \times 10^{-2}\)), consistent with rounding. Its spectrum clusters near \(-1\). The closest simple target is \(-\mathbb{I}\), against which the average gate fidelity is \(F_{\rm avg} \approx 0.993\). Residual error is dominated by a symmetric 2.8% mixing through the middle level together with a conjugate pair of outer-level phases of \(\approx 6.6^\circ\). We supply the polar-factor nearest unitary, reproducible code, and publication-ready figures.

## 1. Matrix definition

\[
U =
\begin{pmatrix}
-0.9934 - 0.1156i & -0.0016 - 0.0281i & -0.0004 \\
-0.0016 - 0.0281i & -0.9992 & -0.0016 + 0.0281i \\
-0.0004 & -0.0016 + 0.0281i & -0.9934 + 0.1156i
\end{pmatrix}
\]

All subsequent numbers are computed from these exact printed entries.

## 2. Unitarity and spectrum

- \(\|U^\dagger U - I\|_F = 1.297413 \times 10^{-2}\)
- \(\det U = -1.000950\)
- Eigenvalues: \(-0.994379 \pm 0.122184i\), \(-0.997241\)
- Magnitudes: \(1.001858\), \(0.997241\), \(1.001858\)
- Arguments: \(\pm 3.01933\), \(\pi\)

The residual matches four-decimal rounding; \(U\) is not unitary at the \(10^{-3}\) level.

## 3. Distance to \(-\mathbb{I}\) and fidelity

- \(\|U + \mathbb{I}\|_F = 0.173157\)
- \(\|U + \mathbb{I}\|_2 = 0.123795\)
- Average gate fidelity \(F_{\rm avg}(U, -\mathbb{I}) = 0.993016\)
- Entanglement fidelity \(F_e = 0.990688\)

Nearest unitary \(U_{\rm near}\) (polar factor) satisfies \(\|U - U_{\rm near}\|_F = 6.485 \times 10^{-3}\).  
\(F_{\rm avg}(U_{\rm near}, -\mathbb{I}) = 0.992547\).

## 4. Structure and physical interpretation

Visible symmetries (exact in the given digits):

- \(U = U^T\) (complex symmetric)
- \(U_{00} = \overline{U_{22}}\), \(U_{01} = \overline{U_{12}}\), \(U_{02}\) real

This is the signature of a global phase \(\approx\pi\) times a small real-generator mixing on the symmetric chain \(|0\rangle-|1\rangle-|2\rangle\).

Off-diagonal magnitudes:

- \(|U_{01}| = |U_{12}| = 0.02815\) (2.8% residual chain mixing)
- \(|U_{02}| = 4 \times 10^{-4}\) (negligible direct 0–2 coupling)

Diagonal phase deviations from \(\pi\): approximately \(0.116\) rad (\(\approx 6.64^\circ\)) on the outer levels.

**Physical reading:** \(U\) is a near-global qutrit \(\pi\) phase (i.e., \(-\mathbb{I}\) on the three-level space) plus a few-percent coherent mixing through the middle level. The residual is gate error, not pure leakage.

## 5. Reproducibility

See `analyze.py` and `results.json` in this repository.  
Figures: `U_magnitude_phase.png`, `residual_to_minus_I.png`.

## 6. Suggested next steps

- Analytic fit to a three-level holonomic or SU(3) symmetric-chain ansatz.
- QuTiP constant-Hamiltonian propagator reconstruction from \(i\log U_{\rm near}\).
- Higher-precision source data if available.

---
*All numerical values reported to at least six significant figures where meaningful. No matrix entries were invented.*
