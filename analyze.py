#!/usr/bin/env python3
"""
Upgraded analysis of the reconstructed 3-level (qutrit) propagator U.
Publication-ready numerical results, nearest-unitary projection,
fidelity estimates, and residual structure.
All numbers computed from the printed 4-decimal entries exactly.
"""
import numpy as np
from numpy.linalg import svd, det, norm, eigvals, eig
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
import json

np.set_printoptions(precision=10, suppress=False, linewidth=140)

U = np.array([
    [-0.9934 - 0.1156j, -0.0016 - 0.0281j, -0.0004 + 0.0j],
    [-0.0016 - 0.0281j, -0.9992 + 0.0000j, -0.0016 + 0.0281j],
    [-0.0004 + 0.0000j, -0.0016 + 0.0281j, -0.9934 + 0.1156j],
], dtype=complex)

def frobenius(A):
    return np.linalg.norm(A, 'fro')

def polar_unitary(M):
    """Nearest unitary in Frobenius norm via polar decomposition (SVD)."""
    P, S, Qh = svd(M)
    return P @ Qh

def average_gate_fidelity(U, V):
    """Average gate fidelity for d-level matrices (Nielsen & Chuang / Horodecki)."""
    d = U.shape[0]
    ov = np.trace(V.conj().T @ U)
    return (np.abs(ov)**2 + d) / (d * (d + 1))

def entanglement_fidelity(U, V):
    d = U.shape[0]
    ov = np.trace(V.conj().T @ U)
    return np.abs(ov)**2 / d**2

# --- Core diagnostics ---
UdU = U.conj().T @ U
res_unit = frobenius(UdU - np.eye(3))
detU = det(U)
evals = eigvals(U)
mags = np.abs(evals)
args = np.angle(evals)

U_near = polar_unitary(U)
res_to_near = frobenius(U - U_near)

target = -np.eye(3)
dist_F = frobenius(U + np.eye(3))
dist_2 = norm(U + np.eye(3), 2)
F_avg = average_gate_fidelity(U, target)
F_e = entanglement_fidelity(U, target)
F_avg_near = average_gate_fidelity(U_near, target)

# Off-diagonal magnitudes
off_01 = np.abs(U[0,1])
off_02 = np.abs(U[0,2])
off_12 = np.abs(U[1,2])

# Phase deviations from pure -1
diag_phase = np.angle(np.diag(U))
phase_dev = np.abs(diag_phase - np.pi)

results = {
    "matrix_as_printed": U.tolist(),
    "unitarity_residual_F": float(res_unit),
    "det": complex(detU),
    "eigenvalues": evals.tolist(),
    "eigenvalue_magnitudes": mags.tolist(),
    "eigenvalue_arguments_rad": args.tolist(),
    "distance_to_minus_I_F": float(dist_F),
    "distance_to_minus_I_2": float(dist_2),
    "nearest_unitary_residual_F": float(res_to_near),
    "F_avg_vs_minus_I": float(F_avg),
    "F_e_vs_minus_I": float(F_e),
    "F_avg_nearest_unitary_vs_minus_I": float(F_avg_near),
    "off_diagonal_magnitudes": {
        "01": float(off_01),
        "02": float(off_02),
        "12": float(off_12)
    },
    "diagonal_phase_deviation_from_pi_rad": phase_dev.tolist()
}

with open("results.json", "w") as f:
    json.dump(results, f, indent=2, default=str)

print("=== CORE RESULTS ===")
print(f"||U†U - I||_F = {res_unit:.6e}")
print(f"det(U) = {detU}")
print(f"eigenvalues: {evals}")
print(f"|λ|: {mags}")
print(f"arg(λ): {args}")
print(f"||U + I||_F = {dist_F:.6f}")
print(f"||U + I||_2 = {dist_2:.6f}")
print(f"||U - U_near||_F = {res_to_near:.6e}")
print(f"F_avg(U, -I) = {F_avg:.6f}")
print(f"F_e(U, -I) = {F_e:.6f}")
print(f"F_avg(U_near, -I) = {F_avg_near:.6f}")

# --- Figures ---
plt.style.use('default')
fig, axes = plt.subplots(1, 2, figsize=(10, 4.5))

# Magnitude
im0 = axes[0].imshow(np.abs(U), cmap='viridis', vmin=0, vmax=1)
axes[0].set_title(r"$|U_{jk}|$")
axes[0].set_xticks([0,1,2]); axes[0].set_yticks([0,1,2])
plt.colorbar(im0, ax=axes[0], fraction=0.046)

# Argument
im1 = axes[1].imshow(np.angle(U), cmap='twilight', vmin=-np.pi, vmax=np.pi)
axes[1].set_title(r"$\arg(U_{jk})$")
axes[1].set_xticks([0,1,2]); axes[1].set_yticks([0,1,2])
plt.colorbar(im1, ax=axes[1], fraction=0.046)

plt.tight_layout()
plt.savefig("U_magnitude_phase.png", dpi=200, bbox_inches='tight')
plt.close()

# Residual to -I
fig, ax = plt.subplots(figsize=(5, 4))
im = ax.imshow(np.abs(U + np.eye(3)), cmap='magma')
ax.set_title(r"$|U + \mathbb{I}|$")
ax.set_xticks([0,1,2]); ax.set_yticks([0,1,2])
plt.colorbar(im, ax=ax)
plt.tight_layout()
plt.savefig("residual_to_minus_I.png", dpi=200, bbox_inches='tight')
plt.close()

print("Figures written.")
print("Analysis complete.")
