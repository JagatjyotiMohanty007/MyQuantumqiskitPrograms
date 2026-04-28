"""
Section 4: Operators
File 27: Multi-Qubit Operators
Author: Qiskit Learning Path
Description: Multi-qubit operators (CX, CZ, SWAP, Toffoli, etc.)
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 4.3: MULTI-QUBIT OPERATORS")
print("=" * 60)

# ============================================================================
# 1. CONTROLLED GATES BASICS
# ============================================================================
print("\n1. CONTROLLED GATES")
print("-" * 60)
print("Controlled gates apply operation only if control qubit is |1⟩")
print("Notation: C-U means controlled-U")

# ============================================================================
# 2. CNOT GATE (Controlled-X)
# ============================================================================
print("\n2. CNOT GATE (Controlled-X)")
print("-" * 60)

qc_cnot = QuantumCircuit(2, 2)
qc_cnot.h(0)           # Create superposition on control
qc_cnot.cx(0, 1)       # CNOT: control=0, target=1
qc_cnot.measure([0,1], [0,1])

print("CNOT (Controlled-NOT):")
print("  If control=|1⟩, flip target")
print("  else, do nothing")
print("  Creates entanglement")

print(f"\nCircuit:\n{qc_cnot}")

# Test CNOT behavior
simulator = AerSimulator()
result = simulator.run(qc_cnot, shots=100).result()
counts = result.get_counts()
print(f"Measurement results: {counts}")
print("Notice: results show 00 or 11 (entanglement)")

# ============================================================================
# 3. CONTROLLED-Z GATE
# ============================================================================
print("\n3. CONTROLLED-Z GATE")
print("-" * 60)

qc_cz = QuantumCircuit(2)
qc_cz.h([0, 1])        # Superposition
qc_cz.cz(0, 1)         # Controlled-Z

print("CZ gate: Phase flip if both qubits are |1⟩")
print("  |00⟩ → |00⟩")
print("  |01⟩ → |01⟩")
print("  |10⟩ → |10⟩")
print("  |11⟩ → -|11⟩ (phase flip)")

# ============================================================================
# 4. SWAP GATE
# ============================================================================
print("\n4. SWAP GATE")
print("-" * 60)

qc_swap = QuantumCircuit(2, 2)
qc_swap.x(0)           # Set qubit 0 to |1⟩
qc_swap.swap(0, 1)     # Swap qubits
qc_swap.measure([0,1], [0,1])

print("SWAP gate: Exchange two qubits")
print("  (a, b) → (b, a)")

# ============================================================================
# 5. iSWAP GATE
# ============================================================================
print("\n5. iSWAP GATE")
print("-" * 60)

qc_iswap = QuantumCircuit(2)
qc_iswap.h([0, 1])     # Create superposition
qc_iswap.iswap(0, 1)   # iSWAP gate

print("iSWAP gate: Swap with phase")
print("  (a, b) → (ib, ia) with i phase factor")
print("  Useful in quantum simulation")

# ============================================================================
# 6. TWO-QUBIT ROTATION GATES
# ============================================================================
print("\n6. TWO-QUBIT ROTATION GATES")
print("-" * 60)

qc_2rot = QuantumCircuit(2)
qc_2rot.rxx(np.pi/4, 0, 1)  # XX interaction
qc_2rot.ryy(np.pi/3, 0, 1)  # YY interaction
qc_2rot.rzz(np.pi/6, 0, 1)  # ZZ interaction

print("RXX(θ): Ising XX coupling")
print("RYY(θ): Ising YY coupling")
print("RZZ(θ): Ising ZZ coupling")

# ============================================================================
# 7. TOFFOLI GATE (CCNOT)
# ============================================================================
print("\n7. TOFFOLI GATE (CCNOT)")
print("-" * 60)

qc_toffoli = QuantumCircuit(3, 3)
qc_toffoli.h(0)        # Create superposition on first control
qc_toffoli.x(1)        # Set second control to |1⟩
qc_toffoli.ccx(0, 1, 2)  # Toffoli: controls=(0,1), target=2
qc_toffoli.measure([0,1,2], [0,1,2])

print("Toffoli (CCNOT): Controlled-Controlled-NOT")
print("  Flips target only if BOTH controls are |1⟩")
print("  Reversible universal gate")

# ============================================================================
# 8. FREDKIN GATE (CSWAP)
# ============================================================================
print("\n8. FREDKIN GATE (CSWAP)")
print("-" * 60)

qc_fredkin = QuantumCircuit(3)
qc_fredkin.x(0)        # Set control to |1⟩
qc_fredkin.x(1)        # Set target 1 to |1⟩
qc_fredkin.cswap(0, 1, 2)  # Controlled-SWAP

print("Fredkin (CSWAP): Controlled-SWAP")
print("  Swaps targets only if control is |1⟩")
print("  Universal reversible gate")

# ============================================================================
# 9. MULTI-QUBIT GATE COMBINATIONS
# ============================================================================
print("\n9. MULTI-QUBIT GATE COMBINATIONS")
print("-" * 60)

qc_multi = QuantumCircuit(4, 4)
qc_multi.h([0, 1])          # Superposition
qc_multi.cx(0, 2)           # CNOT
qc_multi.cx(1, 3)           # CNOT
qc_multi.swap(2, 3)         # SWAP
qc_multi.measure([0,1,2,3], [0,1,2,3])

print("Complex circuit with multiple gates:")
print(f"{qc_multi}")

# ============================================================================
# 10. ENTANGLEMENT WITH MULTI-QUBIT GATES
# ============================================================================
print("\n10. CREATING ENTANGLEMENT")
print("-" * 60)

# Bell state creation
qc_bell = QuantumCircuit(2, 2)
qc_bell.h(0)           # Hadamard on first qubit
qc_bell.cx(0, 1)       # CNOT creates entanglement
qc_bell.measure([0,1], [0,1])

print("Bell state (entangled state) creation:")
print("  H on qubit 0")
print("  CNOT with control=0, target=1")
print("  Results: |00⟩ or |11⟩ (correlated)")

result = simulator.run(qc_bell, shots=100).result()
counts = result.get_counts()
print(f"\nMeasurement results: {counts}")

print("\n" + "=" * 60)
print("END OF SECTION 4.3")
print("=" * 60)
