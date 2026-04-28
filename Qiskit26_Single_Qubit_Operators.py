"""
Section 4: Operators
File 26: Single-Qubit Operators
Author: Qiskit Learning Path
Description: All single-qubit quantum operators and their applications.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 4.2: SINGLE-QUBIT OPERATORS")
print("=" * 60)

# ============================================================================
# 1. PAULI GATES (X, Y, Z)
# ============================================================================
print("\n1. PAULI GATES")
print("-" * 60)

qc_pauli = QuantumCircuit(3, 3, name='Pauli Gates')
qc_pauli.x(0)      # X gate (NOT)
qc_pauli.y(1)      # Y gate
qc_pauli.z(2)      # Z gate
qc_pauli.measure([0, 1, 2], [0, 1, 2])

print("X gate: Bit flip")
print("  |0⟩ → |1⟩")
print("  |1⟩ → |0⟩")

print("\nY gate: Bit and phase flip")
print("  |0⟩ → i|1⟩")
print("  |1⟩ → -i|0⟩")

print("\nZ gate: Phase flip")
print("  |0⟩ → |0⟩")
print("  |1⟩ → -|1⟩")

# ============================================================================
# 2. HADAMARD GATE
# ============================================================================
print("\n2. HADAMARD GATE (H)")
print("-" * 60)

qc_h = QuantumCircuit(1, 1)
qc_h.h(0)
qc_h.measure(0, 0)

print("Hadamard gate creates equal superposition")
print("  H|0⟩ = (|0⟩ + |1⟩)/√2")
print("  H|1⟩ = (|0⟩ - |1⟩)/√2")
print("  H = [[1  1], [1 -1]] / √2")

# Simulate to see equal distribution
simulator = AerSimulator()
result = simulator.run(qc_h, shots=100).result()
counts = result.get_counts()
print(f"\nMeasurement results (100 shots): {counts}")

# ============================================================================
# 3. PHASE GATES (S, T)
# ============================================================================
print("\n3. PHASE GATES (S, T)")
print("-" * 60)

# S gate (90 degree phase)
qc_s = QuantumCircuit(1)
qc_s.h(0)      # Start in superposition
qc_s.s(0)      # Apply S gate
print("S gate: 90° phase rotation")
print("  Matrix: [[1, 0], [0, i]]")

# T gate (45 degree phase)
qc_t = QuantumCircuit(1)
qc_t.h(0)      # Start in superposition
qc_t.t(0)      # Apply T gate
print("\nT gate: 45° phase rotation")
print("  Matrix: [[1, 0], [0, e^(iπ/4)]]")

# ============================================================================
# 4. ROTATION GATES (RX, RY, RZ)
# ============================================================================
print("\n4. ROTATION GATES (RX, RY, RZ)")
print("-" * 60)

qc_rot = QuantumCircuit(3, name='Rotation Gates')
qc_rot.rx(np.pi/4, 0)   # Rotate around X-axis by π/4
qc_rot.ry(np.pi/3, 1)   # Rotate around Y-axis by π/3
qc_rot.rz(np.pi/6, 2)   # Rotate around Z-axis by π/6

print("RX(θ): Rotation around X-axis by angle θ")
print("RY(θ): Rotation around Y-axis by angle θ")
print("RZ(θ): Rotation around Z-axis by angle θ")

print(f"\nCircuit with rotations:\n{qc_rot}")

# ============================================================================
# 5. GLOBAL PHASE GATE
# ============================================================================
print("\n5. GLOBAL PHASE GATE (U)")
print("-" * 60)

# U3 gate: U3(θ, φ, λ)
qc_u = QuantumCircuit(1)
qc_u.u(np.pi/4, 0, np.pi/2, 0)

print("U3 gate: General single-qubit unitary")
print("  U3(θ, φ, λ) combines all single-qubit rotations")
print("  Can implement any single-qubit operation")

# ============================================================================
# 6. IDENTITY GATE
# ============================================================================
print("\n6. IDENTITY GATE")
print("-" * 60)

qc_id = QuantumCircuit(2)
qc_id.id(0)    # Identity on qubit 0
qc_id.id(1)    # Identity on qubit 1

print("Identity gate: No operation")
print("  |ψ⟩ → |ψ⟩ (unchanged)")
print("  Useful for timing and delays")

# ============================================================================
# 7. COMBINING SINGLE-QUBIT GATES
# ============================================================================
print("\n7. GATE COMBINATIONS")
print("-" * 60)

qc_combo = QuantumCircuit(1, 1, name='Combined Gates')
qc_combo.h(0)           # Superposition
qc_combo.t(0)           # Phase rotation
qc_combo.h(0)           # Back to Z-basis
qc_combo.measure(0, 0)

print("Combining gates creates new effects:")
print("Example: H → T → H creates measurement basis rotation")

# ============================================================================
# 8. GATE EQUIVALENCES
# ============================================================================
print("\n8. GATE EQUIVALENCES")
print("-" * 60)

# Double application
qc_equiv1 = QuantumCircuit(1)
qc_equiv1.x(0)
qc_equiv1.x(0)
print("X gate twice = Identity (X² = I)")

# Another equivalence
qc_equiv2 = QuantumCircuit(1)
qc_equiv2.h(0)
qc_equiv2.h(0)
print("H gate twice = Identity (H² = I)")

# ============================================================================
# 9. QUANTUM GATES CIRCUIT
# ============================================================================
print("\n9. COMPLETE SINGLE-QUBIT CIRCUIT")
print("-" * 60)

qc_complete = QuantumCircuit(5, 5)
qc_complete.h(0)          # Create superposition
qc_complete.s(1)          # Phase gate
qc_complete.t(2)          # T gate
qc_complete.rx(np.pi/6, 3)  # Rotation
qc_complete.measure([0,1,2,3,4], [0,1,2,3,4])

print(f"Complete circuit:\n{qc_complete}")

# ============================================================================
# 10. SINGLE-QUBIT GATES SUMMARY
# ============================================================================
print("\n10. SINGLE-QUBIT GATES SUMMARY")
print("-" * 60)

gates_info = {
    "X": "Bit flip (Pauli-X)",
    "Y": "Bit and phase flip",
    "Z": "Phase flip (Pauli-Z)",
    "H": "Hadamard (superposition)",
    "S": "90° phase gate",
    "T": "45° phase gate",
    "RX": "Rotation around X",
    "RY": "Rotation around Y",
    "RZ": "Rotation around Z",
    "U": "General unitary"
}

for gate, desc in gates_info.items():
    print(f"  {gate}: {desc}")

print("\n" + "=" * 60)
print("END OF SECTION 4.2")
print("=" * 60)
