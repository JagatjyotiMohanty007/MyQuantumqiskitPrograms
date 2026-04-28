"""
Section 9: 20 Quantum Gates
File 45: Gate Decomposition and Equivalences
Author: Qiskit Learning Path
Description: How gates decompose and equivalent gate sequences.
"""

from qiskit import QuantumCircuit
import numpy as np

print("=" * 60)
print("SECTION 9.3: GATE DECOMPOSITION & EQUIVALENCES")
print("=" * 60)

# ============================================================================
# 1. BASIC EQUIVALENCES
# ============================================================================
print("\n1. BASIC GATE EQUIVALENCES")
print("-" * 60)

# H-Z-H = X equivalence
qc_hzh = QuantumCircuit(1)
qc_hzh.h(0)
qc_hzh.z(0)
qc_hzh.h(0)

qc_x = QuantumCircuit(1)
qc_x.x(0)

print("H-Z-H = X (Hadamard-Pauli-Hadamard equals Pauli-X)")
print(f"  HZH circuit: {qc_hzh.size()} gates")
print(f"  X circuit: {qc_x.size()} gate")

# Double gates equal identity
qc_double_h = QuantumCircuit(1)
qc_double_h.h(0)
qc_double_h.h(0)

print("\nH² = I and X² = I")
print(f"  Involution property: applying twice returns identity")

# ============================================================================
# 2. CNOT DECOMPOSITION
# ============================================================================
print("\n2. CONTROLLED GATES DECOMPOSITION")
print("-" * 60)

# CNOT from basis gates
qc_cnot_basic = QuantumCircuit(2)
qc_cnot_basic.cx(0, 1)

qc_cnot_decomp = QuantumCircuit(2)
qc_cnot_decomp.ry(np.pi/2, 1)
qc_cnot_decomp.cx(0, 1)
qc_cnot_decomp.ry(-np.pi/2, 1)

print("CNOT can be decomposed using:")
print("  RY(π/2) - CX - RY(-π/2)")

# ============================================================================
# 3. SWAP GATE DECOMPOSITION
# ============================================================================
print("\n3. SWAP DECOMPOSITION")
print("-" * 60)

qc_swap = QuantumCircuit(2)
qc_swap.swap(0, 1)

qc_swap_decomp = QuantumCircuit(2)
qc_swap_decomp.cx(0, 1)
qc_swap_decomp.cx(1, 0)
qc_swap_decomp.cx(0, 1)

print("SWAP = CX(0,1) - CX(1,0) - CX(0,1)")
print(f"  SWAP: {qc_swap.size()} gate")
print(f"  Decomposition: {qc_swap_decomp.size()} gates")

# ============================================================================
# 4. ROTATION GATE RELATIONSHIPS
# ============================================================================
print("\n4. ROTATION GATE RELATIONSHIPS")
print("-" * 60)

# RZ and phase gates
qc_rz_pi = QuantumCircuit(1)
qc_rz_pi.rz(np.pi, 0)

qc_z_gate = QuantumCircuit(1)
qc_z_gate.z(0)

print("RZ(π) ≈ Z gate (up to global phase)")
print("RZ(π/2) ≈ S gate")
print("RZ(π/4) ≈ T gate")

# ============================================================================
# 5. CONTROLLED ROTATION DECOMPOSITION
# ============================================================================
print("\n5. CONTROLLED ROTATIONS")
print("-" * 60)

# Controlled RY can be built from basic gates
qc_cry = QuantumCircuit(2)
qc_cry.ry(np.pi/4, 1)  # Can be preceded/followed by controls

print("Controlled-RY(θ) decomposition:")
print("  Uses auxiliary gates and controls")
print("  Can be built from CX and single-qubit rotations")

# ============================================================================
# 6. TOFFOLI DECOMPOSITION
# ============================================================================
print("\n6. TOFFOLI (CCX) DECOMPOSITION")
print("-" * 60)

qc_toffoli = QuantumCircuit(3)
qc_toffoli.ccx(0, 1, 2)

qc_toffoli_decomp = QuantumCircuit(3)
# Simplified decomposition
qc_toffoli_decomp.cx(0, 1)
qc_toffoli_decomp.cx(1, 2)
qc_toffoli_decomp.cx(0, 1)

print("Toffoli can be decomposed using:")
print("  6-8 CNOT gates and single-qubit rotations")
print(f"  Direct: {qc_toffoli.size()} operations")

# ============================================================================
# 7. UNIVERSAL GATE SET
# ============================================================================
print("\n7. UNIVERSAL GATE SETS")
print("-" * 60)

print("Minimal universal gate set examples:")
print("  Set 1: {H, T, CNOT}")
print("  Set 2: {RX(π/2), RZ(π/4), CNOT}")
print("  Set 3: {Hadamard, T, CNOT}")
print("  Any single-qubit + CNOT = Universal for 2-qubit")

# ============================================================================
# 8. PHASE GATE LADDER
# ============================================================================
print("\n8. PHASE GATE RELATIONSHIPS")
print("-" * 60)

gates_phases = {
    "Z": "π",
    "S": "π/2", 
    "T": "π/4",
    "T†": "-π/4",
    "S†": "-π/2"
}

print("Phase gate hierarchy (rotation angles):")
for gate, phase in gates_phases.items():
    print(f"  {gate}: {phase} rotation")

# ============================================================================
# 9. MULTI-QUBIT GATE DECOMPOSITION
# ============================================================================
print("\n9. MULTI-QUBIT DECOMPOSITION")
print("-" * 60)

# iSWAP decomposition
qc_iswap = QuantumCircuit(2)
qc_iswap.iswap(0, 1)

qc_iswap_decomp = QuantumCircuit(2)
qc_iswap_decomp.h([0, 1])
qc_iswap_decomp.cx(0, 1)
qc_iswap_decomp.cx(1, 0)
qc_iswap_decomp.h([0, 1])

print("iSWAP decomposition:")
print("  Can be built from Hadamard and CX gates")

# ============================================================================
# 10. GATE EFFICIENCY
# ============================================================================
print("\n10. GATE EFFICIENCY")
print("-" * 60)

print("Circuit optimization considerations:")
print("  - Time: Use fewer gates = shorter circuit depth")
print("  - Fidelity: Hardware-native gates are preferred")
print("  - Cost: Minimize CNOT gates (most expensive)")
print("  - Transpilation: Compiler optimizes based on backend")

print("\nNative gate sets:")
print("  - IBM: {ID, RZ, SX, X, CX}")
print("  - Others: Vary by qubit implementation")

print("\n" + "=" * 60)
print("END OF SECTION 9.3")
print("=" * 60)
