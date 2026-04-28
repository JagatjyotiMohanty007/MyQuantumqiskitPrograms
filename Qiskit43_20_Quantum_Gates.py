"""
Section 9: 20 Quantum Gates in IBM Qiskit
File 43: Single-Qubit Gates overview
File 44: Multi-Qubit Gates overview
File 45: Parametric Gates
File 46: Custom Gates and Combinations
Author: Qiskit Learning Path
Description: Complete reference of 20+ quantum gates available in Qiskit.
"""

from qiskit import QuantumCircuit
import numpy as np

print("=" * 60)
print("SECTION 9: 20 QUANTUM GATES IN IBM QISKIT")
print("=" * 60)

# ============================================================================
# GATE 1-4: PAULI GATES (X, Y, Z) + IDENTITY
# ============================================================================
print("\n1-4. PAULI GATES & IDENTITY")
print("-" * 60)

qc_pauli = QuantumCircuit(4)
qc_pauli.id(0)   # Identity
qc_pauli.x(1)    # Pauli-X (bit flip)
qc_pauli.y(2)    # Pauli-Y
qc_pauli.z(3)    # Pauli-Z (phase flip)

print("1. I (Identity): No operation")
print("2. X (Pauli-X): Bit flip |0⟩↔|1⟩")
print("3. Y (Pauli-Y): Bit and phase flip")
print("4. Z (Pauli-Z): Phase flip - |1⟩→-|1⟩")
print(f"Circuit with all 4:\n{qc_pauli}")

# ============================================================================
# GATE 5: HADAMARD
# ============================================================================
print("\n5. HADAMARD (H)")
print("-" * 60)

qc_h = QuantumCircuit(1)
qc_h.h(0)
print("H (Hadamard): Creates superposition")
print("  H|0⟩ = (|0⟩ + |1⟩)/√2")
print("  H|1⟩ = (|0⟩ - |1⟩)/√2")

# ============================================================================
# GATES 6-7: PHASE GATES (S, T)
# ============================================================================
print("\n6-7. PHASE GATES (S, T)")
print("-" * 60)

qc_phase = QuantumCircuit(2)
qc_phase.s(0)   # S gate
qc_phase.t(1)   # T gate

print("6. S gate: 90° phase rotation")
print("   Matrix diagonal [1, i]")
print("7. T gate: 45° phase rotation") 
print("   Matrix diagonal [1, e^(iπ/4)]")

# ============================================================================
# GATES 8-10: ROTATION GATES (RX, RY, RZ)
# ============================================================================
print("\n8-10. ROTATION GATES (RX, RY, RZ)")
print("-" * 60)

qc_rot = QuantumCircuit(3)
qc_rot.rx(np.pi/4, 0)   # Rotation around X
qc_rot.ry(np.pi/3, 1)   # Rotation around Y
qc_rot.rz(np.pi/6, 2)   # Rotation around Z

print("8. RX(θ): Rotation around X-axis by angle θ")
print("9. RY(θ): Rotation around Y-axis by angle θ")
print("10. RZ(θ): Rotation around Z-axis by angle θ")

# ============================================================================
# GATE 11: GENERAL UNITARY (U)
# ============================================================================
print("\n11. UNIVERSAL UNITARY (U3, U)")
print("-" * 60)

qc_u = QuantumCircuit(1)
qc_u.u(np.pi/4, 0, np.pi/2, 0)

print("11. U(θ, φ, λ): General single-qubit unitary")
print("    Can implement any single-qubit gate")
print("    Parameterized by 3 angles")

# ============================================================================
# GATE 12: CNOT (CONTROLLED-X)
# ============================================================================
print("\n12. CNOT (CONTROLLED-X)")
print("-" * 60)

qc_cnot = QuantumCircuit(2)
qc_cnot.cx(0, 1)

print("12. CX (CNOT): Controlled-NOT")
print("    Flips target if control=|1⟩")
print("    Creates entanglement")

# ============================================================================
# GATES 13-14: CONTROLLED PHASE GATES (CZ, CS, CT)
# ============================================================================
print("\n13-14. CONTROLLED PHASE GATES (CZ, CS)")
print("-" * 60)

qc_cphase = QuantumCircuit(2)
qc_cphase.cz(0, 1)

print("13. CZ: Controlled-Z gate")
print("    Applies Z if both =|1⟩")
print("14. CY: Controlled-Y gate")

# ============================================================================
# GATE 15: SWAP
# ============================================================================
print("\n15. SWAP")
print("-" * 60)

qc_swap = QuantumCircuit(2)
qc_swap.swap(0, 1)

print("15. SWAP: Exchange two qubits")
print("    (a,b) → (b,a)")

# ============================================================================
# GATE 16: ISING GATES (RXX, RYY, RZZ)
# ============================================================================
print("\n16-17. ISING/INTERACTION GATES")
print("-" * 60)

qc_ising = QuantumCircuit(2)
qc_ising.rxx(np.pi/4, 0, 1)
qc_ising.ryy(np.pi/4, 0, 1)

print("16. RXX(θ): XX interaction")
print("17. RYY(θ): YY interaction")

# ============================================================================
# GATE 18: TOFFOLI (CCNOT)
# ============================================================================
print("\n18. TOFFOLI (CCNOT)")
print("-" * 60)

qc_toff = QuantumCircuit(3)
qc_toff.ccx(0, 1, 2)

print("18. CCX (Toffoli): Controlled-Controlled-NOT")
print("    Flips target if BOTH controls =|1⟩")
print("    Universal reversible gate")

# ============================================================================
# GATE 19: FREDKIN (CSWAP)
# ============================================================================
print("\n19. FREDKIN (CSWAP)")
print("-" * 60)

qc_fredkin = QuantumCircuit(3)
qc_fredkin.cswap(0, 1, 2)

print("19. CSWAP (Fredkin): Controlled-SWAP")
print("    Swaps targets if control=|1⟩")

# ============================================================================
# GATE 20: iSWAP
# ============================================================================
print("\n20. iSWAP")
print("-" * 60)

qc_iswap = QuantumCircuit(2)
qc_iswap.iswap(0, 1)

print("20. iSWAP: Swap with phase")
print("    (a,b) → (ib, ia)")

# ============================================================================
# GATE 21: RZZ (for completeness)
# ============================================================================
print("\n21. RZZ (BONUS)")
print("-" * 60)

qc_rzz = QuantumCircuit(2)
qc_rzz.rzz(np.pi/4, 0, 1)

print("21. RZZ(θ): ZZ interaction")
print("    Used in QAOA")

# ============================================================================
# GATE COMPARISON TABLE
# ============================================================================
print("\n" + "=" * 60)
print("COMPLETE GATE REFERENCE TABLE")
print("=" * 60)

gates_ref = {
    "Single-Qubit": {
        "I": "Identity - no operation",
        "X": "Pauli-X - bit flip",
        "Y": "Pauli-Y - bit and phase flip",
        "Z": "Pauli-Z - phase flip",
        "H": "Hadamard - superposition",
        "S": "Phase gate (90°)",
        "T": "T gate (45°)",
        "RX/RY/RZ": "Rotation gates",
        "U": "Universal single-qubit"
    },
    "Two-Qubit": {
        "CX": "Controlled-X (CNOT)",
        "CY": "Controlled-Y",
        "CZ": "Controlled-Z",
        "SWAP": "Swap two qubits",
        "iSWAP": "Swap with phase",
        "RXX": "XX interaction",
        "RYY": "YY interaction",
        "RZZ": "ZZ interaction"
    },
    "Multi-Qubit": {
        "CCX": "Toffoli (CCNOT)",
        "CSWAP": "Fredkin (CSWAP)"
    }
}

for category, gates in gates_ref.items():
    print(f"\n{category}:")
    for gate, desc in gates.items():
        print(f"  {gate}: {desc}")

print("\n" + "=" * 60)
print("END OF SECTION 9")
print("=" * 60)
