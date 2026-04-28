"""
Section 3: Qubits & Registers
File 21: Qubits Basics
Author: Qiskit Learning Path
Description: Introduction to qubits, their properties, and basic operations.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
import numpy as np

print("=" * 60)
print("SECTION 3.1: QUBITS BASICS")
print("=" * 60)

# ============================================================================
# 1. WHAT IS A QUBIT?
# ============================================================================
# A qubit (quantum bit) is the quantum counterpart of a classical bit.
# Key differences:
# - Classical bit: 0 or 1
# - Qubit: Superposition of 0 and 1 simultaneously
# - Superposition: General state |ψ⟩ = α|0⟩ + β|1⟩
#   where α and β are complex numbers and |α|² + |β|² = 1

print("\n1. QUBIT FUNDAMENTALS")
print("-" * 60)
print("Qubit state: |ψ⟩ = α|0⟩ + β|1⟩")
print("  where |α|² + |β|² = 1")
print("  α: probability amplitude for state |0⟩")
print("  β: probability amplitude for state |1⟩")

# ============================================================================
# 2. CREATE QUANTUM CIRCUITS WITH QUBITS
# ============================================================================
print("\n2. CREATING QUANTUM CIRCUITS")
print("-" * 60)

# Create a simple quantum circuit with 1 qubit
qc1 = QuantumCircuit(1, name="Single Qubit Circuit")
print(f"Circuit with 1 qubit:\n{qc1}")

# Create a quantum circuit with 3 qubits
qc2 = QuantumCircuit(3, name="Three Qubit Circuit")
print(f"\nCircuit with 3 qubits:\n{qc2}")

# ============================================================================
# 3. QUBIT INDEXING
# ============================================================================
print("\n3. QUBIT INDEXING")
print("-" * 60)

qc = QuantumCircuit(4)
print("4-qubit circuit:")
print(f"Qubits can be indexed as: 0, 1, 2, 3")
print(f"In Qiskit, qubit 0 is at the BOTTOM (right-most in circuit notation)")
print(f"Circuit diagram:\n{qc}")

# ============================================================================
# 4. QUANTUM REGISTER NAMING
# ============================================================================
print("\n4. QUANTUM REGISTERS")
print("-" * 60)

# Create a named quantum register
qr = QuantumRegister(3, 'q')
qc_named = QuantumCircuit(qr)
print(f"Named register 'q' with 3 qubits:\n{qc_named}")

# Multiple registers
qr1 = QuantumRegister(2, 'ancilla')
qr2 = QuantumRegister(3, 'data')
qc_multi = QuantumCircuit(qr1, qr2)
print(f"\nMultiple registers:\n{qc_multi}")

# ============================================================================
# 5. INITIAL QUBIT STATE
# ============================================================================
print("\n5. INITIAL QUBIT STATE")
print("-" * 60)

# All qubits start in |0⟩ state by default
qc_init = QuantumCircuit(2)
print("Default initial state: ALL qubits in |0⟩ state")
print(f"Circuit:\n{qc_init}")
print("This means: |ψ⟩ = |0⟩ ⊗ |0⟩ = |00⟩")

# ============================================================================
# 6. ACCESSING INDIVIDUAL QUBITS
# ============================================================================
print("\n6. ACCESSING INDIVIDUAL QUBITS")
print("-" * 60)

qr_access = QuantumRegister(3, 'q')
qc_access = QuantumCircuit(qr_access)

print("Access individual qubits from a register:")
print(f"qr[0] = {qr_access[0]}")
print(f"qr[1] = {qr_access[1]}")
print(f"qr[2] = {qr_access[2]}")

# Access qubit from register in circuit
print(f"\nIn circuit: qc.qregs[0][0] = {qc_access.qregs[0][0]}")

# ============================================================================
# 7. QUBIT STATE REPRESENTATION
# ============================================================================
print("\n7. QUBIT STATE REPRESENTATION")
print("-" * 60)

states = {
    "|0⟩": "Ground state",
    "|1⟩": "Excited state",
    "|+⟩": "(|0⟩ + |1⟩)/√2 - Superposition",
    "|-⟩": "(|0⟩ - |1⟩)/√2 - Superposition",
    "|i⟩": "(|0⟩ + i|1⟩)/√2 - Superposition with phase",
}

for state, desc in states.items():
    print(f"{state}: {desc}")

# ============================================================================
# 8. QUBIT PROPERTIES
# ============================================================================
print("\n8. KEY QUBIT PROPERTIES")
print("-" * 60)

properties = {
    "Superposition": "Exist in multiple states simultaneously",
    "Entanglement": "Qubits can be correlated (dependent)",
    "Interference": "Probability amplitudes can cancel or add",
    "Measurement": "Collapse to single classical state upon measurement"
}

for prop, desc in properties.items():
    print(f"  {prop}: {desc}")

# ============================================================================
# 9. CIRCUIT INFO
# ============================================================================
print("\n9. CIRCUIT INFORMATION")
print("-" * 60)

qc_info = QuantumCircuit(5)
print(f"Number of qubits: {qc_info.num_qubits}")
print(f"Circuit qubits: {qc_info.qubits}")
print(f"Circuit size: {qc_info.size()}")
print(f"Circuit depth: {qc_info.depth()}")

print("\n" + "=" * 60)
print("END OF SECTION 3.1")
print("=" * 60)
