"""
Section 3: Qubits & Registers
File 24: Advanced Register Operations
Author: Qiskit Learning Path
Description: Advanced techniques for working with quantum registers.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
import numpy as np


print("=" * 60)
print("SECTION 3.4: ADVANCED REGISTER OPERATIONS")
print("=" * 60)

# ============================================================================
# 1. COMBINING REGISTERS
# ============================================================================
print("\n1. COMBINING QUANTUM REGISTERS")
print("-" * 60)

qr1 = QuantumRegister(2, 'qr1')
qr2 = QuantumRegister(3, 'qr2')
qc_combined = QuantumCircuit(qr1, qr2)

print(f"Combined circuit:\n{qc_combined}")
print(f"Total qubits: {qc_combined.num_qubits}")
print(f"Registers: {[reg.name for reg in qc_combined.qregs]}")

# ============================================================================
# 2. REGISTER OPERATIONS ACROSS CIRCUITS
# ============================================================================
print("\n2. EXTENDING CIRCUITS")
print("-" * 60)

qc1 = QuantumCircuit(2)
qc2 = QuantumCircuit(1)

# Combine two circuits
#qc_combined = qc1.combine(qc2)
#print(f"Combined circuits: {qc_combined.num_qubits} qubits total")
# Combine two circuits (fixed)
qc_combined = QuantumCircuit(qc1.num_qubits + qc2.num_qubits)
print(f"Combined circuits: {qc_combined.num_qubits} qubits total")
# ============================================================================
# 3. TRANSPOSE AND PERMUTATION
# ============================================================================
print("\n3. QUBIT ORDERING AND PERMUTATION")
print("-" * 60)

qr_perm = QuantumRegister(3, 'q')
qc_perm = QuantumCircuit(qr_perm)

print("Original qubit order: q[0], q[1], q[2]")
print("Swap operation example: SWAP(q[0], q[2]) would exchange them")

# ============================================================================
# 4. REGISTER SIZE AND CAPACITY
# ============================================================================
print("\n4. REGISTER SIZE AND CAPACITY")
print("-" * 60)

# Different register sizes for different purposes
qr_small = QuantumRegister(1, 'single')
qr_medium = QuantumRegister(5, 'medium')
qr_large = QuantumRegister(20, 'large')

print(f"Small register: {len(qr_small)} qubit")
print(f"Medium register: {len(qr_medium)} qubits")
print(f"Large register: {len(qr_large)} qubits")

# ============================================================================
# 5. WORKING WITH REGISTER SLICES
# ============================================================================
print("\n5. WORKING WITH REGISTER SLICES")
print("-" * 60)

qr_full = QuantumRegister(8, 'data')

# Create subcircuits with slices
qc_slice1 = QuantumCircuit(qr_full[0:4], name='First Half')
qc_slice2 = QuantumCircuit(qr_full[4:8], name='Second Half')
qc_half = QuantumCircuit(qr_full[::2], name='Even Qubits')

print(f"First half circuit: qubits 0-3")
print(f"Second half circuit: qubits 4-7")
print(f"Even qubits circuit: qubits 0,2,4,6")

# ============================================================================
# 6. MATCHING REGISTER SIZES
# ============================================================================
print("\n6. CLASSICAL AND QUANTUM REGISTER MATCHING")
print("-" * 60)

# Match sizes for measurement
qr_match = QuantumRegister(4, 'q')
cr_match = ClassicalRegister(4, 'c')

qc_match = QuantumCircuit(qr_match, cr_match)
print(f"Quantum: {len(qr_match)} qubits")
print(f"Classical: {cr_match.size} bits")
print(f"Matched: One classical bit per quantum measurement")

# ============================================================================
# 7. MULTIPLE CLASSICAL REGISTERS
# ============================================================================
print("\n7. MULTIPLE CLASSICAL REGISTERS")
print("-" * 60)

qr_multi = QuantumRegister(5, 'q')
cr_result = ClassicalRegister(3, 'result')
cr_flag = ClassicalRegister(2, 'flag')

qc_multi = QuantumCircuit(qr_multi, cr_result, cr_flag)
print(f"Circuit with multiple classical registers:\n{qc_multi}")

# ============================================================================
# 8. ACCESSING REGISTER ELEMENTS
# ============================================================================
print("\n8. ACCESSING INDIVIDUAL REGISTER ELEMENTS")
print("-" * 60)

qr_access = QuantumRegister(3, 'q')
cr_access = ClassicalRegister(3, 'c')
qc_access = QuantumCircuit(qr_access, cr_access)

print("Quantum register access:")
print(f"  qr_access[0]: {qr_access[0]}")
print(f"  qr_access[1]: {qr_access[1]}")
print(f"  qr_access[2]: {qr_access[2]}")

print("\nClassical register access:")
print(f"  cr_access[0]: {cr_access[0]}")
print(f"  cr_access[1]: {cr_access[1]}")
print(f"  cr_access[2]: {cr_access[2]}")

# ============================================================================
# 9. CIRCUIT METADATA WITH REGISTERS
# ============================================================================
print("\n9. CIRCUIT METADATA")
print("-" * 60)

qr_meta = QuantumRegister(3, 'algorithm_qubits')
cr_meta = ClassicalRegister(3, 'measurement_bits')
qc_meta = QuantumCircuit(qr_meta, cr_meta, name='MyQuantumAlgorithm')
qc_meta.metadata = {'author': 'Student', 'topic': 'Superposition'}

print(f"Circuit name: {qc_meta.name}")
print(f"Circuit metadata: {qc_meta.metadata}")
print(f"Circuit info:\n  Qubits: {qc_meta.num_qubits}")
print(f"  Classical bits: {qc_meta.num_clbits}")
print(f"  Registers: {len(qc_meta.qregs)} quantum, {len(qc_meta.cregs)} classical")

# ============================================================================
# 10. BEST PRACTICES FOR REGISTERS
# ============================================================================
print("\n10. BEST PRACTICES")
print("-" * 60)

practices = {
    "Clear Naming": "Use descriptive names: 'data', 'ancilla', 'work'",
    "Logical Grouping": "Group related qubits in same register",
    "Size Matching": "Match classical register size to quantum measurements",
    "Documentation": "Add metadata to explain circuit purpose",
    "Scalability": "Design with expansion in mind"
}

for practice, desc in practices.items():
    print(f"  {practice}: {desc}")

print("\n" + "=" * 60)
print("END OF SECTION 3.4")
print("=" * 60)
