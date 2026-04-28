"""
Section 3: Qubits & Registers
File 22: Quantum Registers
Author: Qiskit Learning Path
Description: Deep dive into quantum registers and their management.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
import numpy as np

print("=" * 60)
print("SECTION 3.2: QUANTUM REGISTERS")
print("=" * 60)

# ============================================================================
# 1. WHAT IS A QUANTUM REGISTER?
# ============================================================================
print("\n1. QUANTUM REGISTER DEFINITION")
print("-" * 60)
print("A Quantum Register is a collection of qubits.")
print("Registers help organize qubits for different purposes:")
print("  - Data qubits")
print("  - Ancilla (auxiliary) qubits")
print("  - Control qubits")

# ============================================================================
# 2. CREATING QUANTUM REGISTERS
# ============================================================================
print("\n2. CREATING QUANTUM REGISTERS")
print("-" * 60)

# Method 1: Implicit creation in QuantumCircuit
qc1 = QuantumCircuit(3)
print(f"Method 1 - Implicit (3 qubits):\n{qc1}")

# Method 2: Explicit QuantumRegister
qr = QuantumRegister(3, 'q')
qc2 = QuantumCircuit(qr)
print(f"\nMethod 2 - Explicit Register 'q':\n{qc2}")

# ============================================================================
# 3. ACCESSING REGISTERS
# ============================================================================
print("\n3. ACCESSING REGISTERS")
print("-" * 60)

qr = QuantumRegister(4, 'myqubits')
qc = QuantumCircuit(qr)

print(f"Register name: {qr.name}")
print(f"Register size: {len(qr)}")
print(f"All qubits in register: {qr[:]}")
print(f"First qubit: {qr[0]}")
print(f"Last qubit: {qr[-1]}")

# ============================================================================
# 4. MULTIPLE REGISTERS
# ============================================================================
print("\n4. MULTIPLE QUANTUM REGISTERS")
print("-" * 60)

# Create multiple registers for different purposes
qr_data = QuantumRegister(3, 'data')
qr_ancilla = QuantumRegister(2, 'ancilla')
cr = ClassicalRegister(3, 'c')

qc_multi = QuantumCircuit(qr_data, qr_ancilla, cr)
print(f"Circuit with multiple registers:\n{qc_multi}")
print(f"\nData register: {qr_data.name} ({len(qr_data)} qubits)")
print(f"Ancilla register: {qr_ancilla.name} ({len(qr_ancilla)} qubits)")
print(f"Classical register: {cr.name} ({cr.size} bits)")

# ============================================================================
# 5. ACCESSING CIRCUIT REGISTERS
# ============================================================================
print("\n5. ACCESSING REGISTERS FROM CIRCUIT")
print("-" * 60)

print(f"Number of quantum registers: {len(qc_multi.qregs)}")
print(f"Quantum registers: {[reg.name for reg in qc_multi.qregs]}")
print(f"Total qubits: {qc_multi.num_qubits}")

# Access specific registers
print(f"\nFirst quantum register: {qc_multi.qregs[0].name}")
print(f"Second quantum register: {qc_multi.qregs[1].name}")

# ============================================================================
# 6. SLICING REGISTERS
# ============================================================================
print("\n6. SLICING QUANTUM REGISTERS")
print("-" * 60)

qr_slice = QuantumRegister(5, 'q')

print(f"Full register: {qr_slice[:]}")
print(f"First 2 qubits: {qr_slice[0:2]}")
print(f"Last 2 qubits: {qr_slice[3:5]}")
print(f"Every other qubit: {qr_slice[::2]}")
print(f"Reversed: {qr_slice[::-1]}")

# ============================================================================
# 7. CLASSICAL REGISTERS
# ============================================================================
print("\n7. CLASSICAL REGISTERS")
print("-" * 60)

# Classical registers store measurement results
qr_q = QuantumRegister(3, 'q')
cr1 = ClassicalRegister(3, 'c')
cr2 = ClassicalRegister(2, 'result')

qc_class = QuantumCircuit(qr_q, cr1, cr2)
print(f"Classical registers in circuit:\n{qc_class}")
print(f"\nClassical Register 1: {cr1.name} ({cr1.size} bits)")
print(f"Classical Register 2: {cr2.name} ({cr2.size} bits)")

# ============================================================================
# 8. MIXED CIRCUIT WITH REGISTERS
# ============================================================================
print("\n8. COMPLETE CIRCUIT WITH MIXED REGISTERS")
print("-" * 60)

# Typical use case
qr_input = QuantumRegister(2, 'input')
qr_work = QuantumRegister(1, 'work')
cr_output = ClassicalRegister(2, 'output')

qc_complete = QuantumCircuit(qr_input, qr_work, cr_output)
print(f"Complete circuit:\n{qc_complete}")

# ============================================================================
# 9. QUBIT AND CLASSICAL BIT INDEXING
# ============================================================================
print("\n9. QUBIT AND BIT INDEXING")
print("-" * 60)

qr_a = QuantumRegister(2, 'a')
qr_b = QuantumRegister(2, 'b')
cr = ClassicalRegister(3, 'c')

qc_idx = QuantumCircuit(qr_a, qr_b, cr)

print("Quantum qubit access:")
print(f"  a[0] = {qr_a[0]}")
print(f"  a[1] = {qr_a[1]}")
print(f"  b[0] = {qr_b[0]}")
print(f"  b[1] = {qr_b[1]}")

print("\nClassical bit access:")
print(f"  c[0] = {cr[0]}")
print(f"  c[1] = {cr[1]}")
print(f"  c[2] = {cr[2]}")

# ============================================================================
# 10. REGISTER BEST PRACTICES
# ============================================================================
print("\n10. BEST PRACTICES")
print("-" * 60)

practices = {
    "Naming": "Use descriptive register names (data, ancilla, work, etc.)",
    "Size": "Match register size to algorithm requirements",
    "Organization": "Group related qubits in same register",
    "Clarity": "Explicitly create registers for complex circuits",
    "Manipulation": "Use slicing for subset operations"
}

for practice, desc in practices.items():
    print(f"  {practice}: {desc}")

print("\n" + "=" * 60)
print("END OF SECTION 3.2")
print("=" * 60)
