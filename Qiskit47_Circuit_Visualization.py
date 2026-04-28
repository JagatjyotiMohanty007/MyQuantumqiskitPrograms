"""
Section 10: Quantum Circuits, Visualization and 4 Simulators
File 47: Circuit Construction and Visualization
Author: Qiskit Learning Path
Description: Building and visualizing quantum circuits.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
import numpy as np

print("=" * 60)
print("SECTION 10.1: CIRCUIT CONSTRUCTION & VISUALIZATION")
print("=" * 60)

# ============================================================================
# 1. CIRCUIT BASICS
# ============================================================================
print("\n1. CIRCUIT FUNDAMENTALS")
print("-" * 60)

# Simple circuit
qc_simple = QuantumCircuit(2, 2)
print(f"Simple circuit: {qc_simple}")

# Named circuit
qc_named = QuantumCircuit(3, 3, name='MyAlgorithm')
print(f"\nNamed circuit: {qc_named.name}")

# Circuit with specifications
qr = QuantumRegister(2, 'q')
cr = ClassicalRegister(2, 'c')
qc_spec = QuantumCircuit(qr, cr)
print(f"Specific registers: {len(qc_spec.qregs)} quantum, {len(qc_spec.cregs)} classical")

# ============================================================================
# 2. CIRCUIT OPERATIONS
# ============================================================================
print("\n2. CIRCUIT OPERATIONS")
print("-" * 60)

# Build circuit step by step
qc_build = QuantumCircuit(3, 3)
print("Building circuit step by step:")

qc_build.h([0, 1, 2])
print(f"  After Hadamard: size={qc_build.size()}")

qc_build.cx(0, 1)
qc_build.cx(1, 2)
print(f"  After entanglement: size={qc_build.size()}")

qc_build.measure([0, 1, 2], [0, 1, 2])
print(f"  After measurement: size={qc_build.size()}")

# ============================================================================
# 3. CIRCUIT DRAWING
# ============================================================================
print("\n3. CIRCUIT DRAWING")
print("-" * 60)

qc_draw = QuantumCircuit(3)
qc_draw.h(0)
qc_draw.cx(0, 1)
qc_draw.cx(1, 2)
qc_draw.measure_all()

print("Circuit text representation:")
print(qc_draw)

# ============================================================================
# 4. CIRCUIT METADATA
# ============================================================================
print("\n4. CIRCUIT METADATA")
print("-" * 60)

qc_meta = QuantumCircuit(2, name='BellState')
qc_meta.metadata = {
    'author': 'Student',
    'description': 'Creates Bell state',
    'date': '2024-04-06',
    'algorithm': 'Entanglement'
}

print("Circuit metadata:")
print(f"  Name: {qc_meta.name}")
for key, value in qc_meta.metadata.items():
    print(f"  {key}: {value}")

# ============================================================================
# 5. CIRCUIT ANALYSIS
# ============================================================================
print("\n5. CIRCUIT ANALYSIS")
print("-" * 60)

qc_analyze = QuantumCircuit(4)
for i in range(4):
    qc_analyze.h(i)
for i in range(3):
    qc_analyze.cx(i, i+1)

print("Circuit statistics:")
print(f"  Qubits: {qc_analyze.num_qubits}")
print(f"  Classical bits: {qc_analyze.num_clbits}")
print(f"  Depth: {qc_analyze.depth()}")
print(f"  Size: {qc_analyze.size()}")
print(f"  Operations: {qc_analyze.count_ops()}")

# ============================================================================
# 6. CIRCUIT COMPOSITION
# ============================================================================
print("\n6. CIRCUIT COMPOSITION")
print("-" * 60)

# Create sub-circuits
def bell_state():
    qc = QuantumCircuit(2, name='Bell')
    qc.h(0)
    qc.cx(0, 1)
    return qc

def hadamard_layer(n):
    qc = QuantumCircuit(n, name='Hadamard')
    for q in range(n):
        qc.h(q)
    return qc

# Compose into main circuit
qc_main = QuantumCircuit(4)
bell = bell_state()
h_layer = hadamard_layer(2)

qc_main.append(bell, [0, 1])
qc_main.append(h_layer, [2, 3])

print("Composed circuit:")
print(f"  Total: {qc_main.size()} gates")
print(qc_main)

# ============================================================================
# 7. CIRCUIT COPYING AND MODIFICATION
# ============================================================================
print("\n7. CIRCUIT COPYING")
print("-" * 60)

# Create original
qc_orig = QuantumCircuit(2)
qc_orig.h([0, 1])
qc_orig.cx(0, 1)

# Copy
qc_copy = qc_orig.copy()

# Modify copy
qc_copy.z(0)

print(f"Original: {qc_orig.size()} gates")
print(f"Copy: {qc_copy.size()} gates")

# ============================================================================
# 8. ADDING AND INSERTING GATES
# ============================================================================
print("\n8. INSERTING GATES")
print("-" * 60)

qc_insert = QuantumCircuit(2)
qc_insert.h([0, 1])

# Get current instructions
print(f"Current gates: {[instr.operation.name for instr in qc_insert.data]}")

# Add more gates
qc_insert.cx(0, 1)
print(f"After CX: {[instr.operation.name for instr in qc_insert.data]}")

# ============================================================================
# 9. CIRCUIT DECOMPOSITION
# ============================================================================
print("\n9. CIRCUIT DECOMPOSITION")
print("-" * 60)

# Build circuit with composite gates
qc_composite = QuantumCircuit(2)
qc_composite.appendix = []
qc_composite.swap(0, 1)
qc_composite.cx(0, 1)

# Decompose into basic gates
qc_decomposed = qc_composite.decompose()

print(f"Original circuit: {qc_composite.size()} gates")
print(f"Decomposed circuit: {qc_decomposed.size()} gates")

# ============================================================================
# 10. PRACTICAL: COMPLETE CIRCUIT
# ============================================================================
print("\n10. PRACTICAL: COMPLETE QUANTUM ALGORITHM")
print("-" * 60)

def complete_algorithm():
    """Complete quantum algorithm circuit"""
    
    # Create circuit
    qr = QuantumRegister(3, 'q')
    cr = ClassicalRegister(3, 'c')
    qc = QuantumCircuit(qr, cr, name='CompleteAlgorithm')
    
    # Step 1: Initialize
    qc.h(qr[0])
    qc.x(qr[1])
    
    # Step 2: Entangle
    for i in range(len(qr)-1):
        qc.cx(qr[i], qr[i+1])
    
    # Step 3: Apply phase
    qc.z(qr[0])
    qc.s(qr[1])
    
    # Step 4: Measure
    qc.measure(qr, cr)
    
    return qc

qc_complete = complete_algorithm()
print(f"Complete algorithm circuit:")
print(f"  Name: {qc_complete.name}")
print(f"  Size: {qc_complete.size()}")
print(f"  Depth: {qc_complete.depth()}")
print(f"\n{qc_complete}")

print("\n" + "=" * 60)
print("END OF SECTION 10.1")
print("=" * 60)
