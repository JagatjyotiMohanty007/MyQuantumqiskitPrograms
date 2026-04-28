"""
Section 3: Qubits & Registers
File 23: Qubit Measurement & Collapse
Author: Qiskit Learning Path
Description: Understanding how qubit measurement works and state collapse.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import numpy as np

print("=" * 60)
print("SECTION 3.3: QUBIT MEASUREMENT & COLLAPSE")
print("=" * 60)

# ============================================================================
# 1. MEASUREMENT BASICS
# ============================================================================
print("\n1. MEASUREMENT FUNDAMENTALS")
print("-" * 60)
print("Measurement collapses a qubit to either |0⟩ or |1⟩")
print("Probabilities depend on superposition coefficients:")
print("  |ψ⟩ = α|0⟩ + β|1⟩")
print("  P(0) = |α|²")
print("  P(1) = |β|²")

# ============================================================================
# 2. BASIC MEASUREMENT
# ============================================================================
print("\n2. BASIC MEASUREMENT EXAMPLE")
print("-" * 60)

# Create circuit with measurement
qr = QuantumRegister(1, 'q')
cr = ClassicalRegister(1, 'c')
qc = QuantumCircuit(qr, cr)

# Measure qubit 0 into classical bit 0
qc.measure(qr[0], cr[0])
print(f"Simple measurement:\n{qc}")
print(f"Circuit operations: {qc.data}")

# ============================================================================
# 3. MEASUREMENT IN COMPUTATIONAL BASIS
# ============================================================================
print("\n3. MEASUREMENT IN COMPUTATIONAL BASIS")
print("-" * 60)

qc_measure = QuantumCircuit(3, 3)
qc_measure.measure([0, 1, 2], [0, 1, 2])
print(f"Measure 3 qubits into 3 classical bits:\n{qc_measure}")

# ============================================================================
# 4. PARTIAL MEASUREMENT
# ============================================================================
print("\n4. PARTIAL MEASUREMENT")
print("-" * 60)

qr_part = QuantumRegister(4, 'q')
cr_part = ClassicalRegister(2, 'c')
qc_partial = QuantumCircuit(qr_part, cr_part)

# Measure only qubits 0 and 2
qc_partial.measure([qr_part[0], qr_part[2]], [cr_part[0], cr_part[1]])
print(f"Partial measurement (qubits 0,2):\n{qc_partial}")

# ============================================================================
# 5. STATE COLLAPSE
# ============================================================================
print("\n5. STATE COLLAPSE CONCEPT")
print("-" * 60)

# Create equal superposition
qc_collapse = QuantumCircuit(1, 1)
qc_collapse.h(0)  # Hadamard creates |+⟩ = (|0⟩ + |1⟩)/√2
qc_collapse.measure(0, 0)
print(f"Equal superposition then measure:\n{qc_collapse}")
print("Before measurement: |ψ⟩ = (|0⟩ + |1⟩)/√2")
print("After measurement: Either |0⟩ or |1⟩ (50% each)")

# ============================================================================
# 6. MEASUREMENT AND DETERMINISM
# ============================================================================
print("\n6. REPEATED MEASUREMENT")
print("-" * 60)

# A measured qubit stays in the measured state
qc_repeat = QuantumCircuit(1, 2)
qc_repeat.h(0)              # Superposition
qc_repeat.measure(0, 0)     # First measurement
qc_repeat.measure(0, 1)     # Second measurement (will be same as first!)
print(f"Measure twice:\n{qc_repeat}")
print("First measurement: Random (50-50)")
print("Second measurement: Deterministic (same as first)")

# ============================================================================
# 7. MEASURING MULTIPLE QUBITS
# ============================================================================
print("\n7. MEASURING MULTIPLE QUBITS")
print("-" * 60)

qc_multi = QuantumCircuit(3, 3)
qc_multi.h([0, 1, 2])  # Create superposition on all qubits
print(f"Before measurement:\n{qc_multi}")

qc_multi.measure([0, 1, 2], [0, 1, 2])
print(f"\nAfter adding measurement:\n{qc_multi}")

# ============================================================================
# 8. BASIS SELECTION
# ============================================================================
print("\n8. MEASUREMENT IN DIFFERENT BASES")
print("-" * 60)

# Measure in standard computational basis (Z-basis)
qc_z = QuantumCircuit(1, 1, name='Z-basis')
qc_z.measure(0, 0)
print("Z-basis (computational): measure in |0⟩, |1⟩ basis")

# Measure in X-basis requires basis rotation
qc_x = QuantumCircuit(1, 1, name='X-basis')
qc_x.h(0)              # Rotate to X-basis
qc_x.measure(0, 0)     # Measure
qc_x.h(0)              # Rotate back (for visualization)
print("X-basis: rotate to |+⟩, |-⟩ basis")

# Measure in Y-basis requires different rotation
qc_y = QuantumCircuit(1, 1, name='Y-basis')
qc_y.s(0)              # Phase rotation
qc_y.h(0)              # Then Hadamard
qc_y.measure(0, 0)     # Measure
print("Y-basis: rotate to |i⟩, |-i⟩ basis")

# ============================================================================
# 9. MEASUREMENT STATISTICS
# ============================================================================
print("\n9. MEASUREMENT STATISTICS")
print("-" * 60)

simulator = AerSimulator()

# Measure |0⟩ state (should always get 0)
qc_zero = QuantumCircuit(1, 1)
qc_zero.measure(0, 0)
result_zero = simulator.run(qc_zero, shots=100).result()
counts_zero = result_zero.get_counts()
print(f"\nMeasuring |0⟩ state (100 shots): {counts_zero}")

# Measure equal superposition (should get ~50% 0, ~50% 1)
qc_super = QuantumCircuit(1, 1)
qc_super.h(0)
qc_super.measure(0, 0)
result_super = simulator.run(qc_super, shots=100).result()
counts_super = result_super.get_counts()
print(f"Measuring superposition (100 shots): {counts_super}")

# ============================================================================
# 10. COMMON MEASUREMENT PATTERNS
# ============================================================================
print("\n10. COMMON MEASUREMENT PATTERNS")
print("-" * 60)

print("Pattern 1: Measure all qubits")
qc_p1 = QuantumCircuit(3, 3)
qc_p1.measure(range(3), range(3))

print("Pattern 2: Measure specific qubits")
qc_p2 = QuantumCircuit(4, 2)
qc_p2.measure([0, 3], [0, 1])

print("Pattern 3: Conditional measurement (post-select)")
qc_p3 = QuantumCircuit(2, 2)
qc_p3.h([0, 1])
qc_p3.measure([0, 1], [0, 1])

print("\n" + "=" * 60)
print("END OF SECTION 3.3")
print("=" * 60)
