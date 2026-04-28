"""
Section 6: Loops
File 33: For Loops in Quantum Programming
Author: Qiskit Learning Path
Description: Using for loops to construct quantum circuits iteratively.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 6.1: FOR LOOPS IN QUANTUM PROGRAMMING")
print("=" * 60)

# ============================================================================
# 1. BASIC FOR LOOP OVER QUBITS
# ============================================================================
print("\n1. BASIC FOR LOOPS OVER QUBITS")
print("-" * 60)

# Create circuit and apply gates to each qubit
qc_loop = QuantumCircuit(5)

print("Applying Hadamard to all qubits:")
for i in range(5):
    qc_loop.h(i)
    print(f"  Applied H to qubit {i}")

print(f"\nCircuit:\n{qc_loop}")

# ============================================================================
# 2. LOOPING WITH CONDITIONS
# ============================================================================
print("\n2. LOOPS WITH CONDITIONS")
print("-" * 60)

qc_cond_loop = QuantumCircuit(6)

print("Apply X gate only to even-indexed qubits:")
for i in range(6):
    if i % 2 == 0:
        qc_cond_loop.x(i)
        print(f"  Applied X to qubit {i}")

print(f"\nCircuit:\n{qc_cond_loop}")

# ============================================================================
# 3. NESTED LOOPS
# ============================================================================
print("\n3. NESTED LOOPS")
print("-" * 60)

qc_nested = QuantumCircuit(4)

print("Applying entanglement pattern:")
for i in range(3):
    for j in range(i+1, 4):
        print(f"  Entangle qubits {i} and {j}")
        qc_nested.cx(i, j)

# Apply again in reverse
for i in range(2, -1, -1):
    for j in range(i+1, 4):
        print(f"  Resume entanglement {i}-{j}")

# ============================================================================
# 4. LOOP OVER REGISTER ELEMENTS
# ============================================================================
print("\n4. LOOPING OVER REGISTER ELEMENTS")
print("-" * 60)

qr = QuantumRegister(4, 'q')
qc_reg = QuantumCircuit(qr)

print("Apply rotation gates using loop:")
for i, qubit in enumerate(qr):
    angle = np.pi * i / len(qr)
    qc_reg.ry(angle, qubit)
    print(f"  Applied RY({angle:.2f}) to {qubit}")

print(f"\nCircuit:\n{qc_reg}")

# ============================================================================
# 5. ITERATIVE GATE CONSTRUCTION
# ============================================================================
print("\n5. ITERATIVE GATE CONSTRUCTION")
print("-" * 60)

qc_iter = QuantumCircuit(3)

print("Build circuit by iteratively adding layers:")
for layer in range(3):
    print(f"  Layer {layer}:")
    for q in range(3):
        qc_iter.rx(np.pi / (2 * (layer + 1)), q)
        print(f"    RX on qubit {q}")
    for q in range(2):
        qc_iter.cx(q, q+1)
        print(f"    CX {q}-{qc_iter+1}")

print(f"\nFinal circuit:\n{qc_iter}")

# ============================================================================
# 6. LOOP WITH MEASUREMENT
# ============================================================================
print("\n6. LOOPS WITH MEASUREMENT")
print("-" * 60)

qr_meas = QuantumRegister(3, 'q')
cr_meas = ClassicalRegister(3, 'c')
qc_meas = QuantumCircuit(qr_meas, cr_meas)

# Apply gates
for qubit in qr_meas:
    qc_meas.h(qubit)

# Measure each qubit
print("Measuring all qubits:")
for qubit, classical_bit in zip(qr_meas, cr_meas):
    qc_meas.measure(qubit, classical_bit)
    print(f"  Measured {qubit} into {classical_bit}")

print(f"\nCircuit:\n{qc_meas}")

# ============================================================================
# 7. LOOP PARAMETERS WITH NUMPY
# ============================================================================
print("\n7. LOOPS WITH NUMPY ARRAYS")
print("-" * 60)

# Create array of angles
angles = np.linspace(0, np.pi, 4)
qc_angles = QuantumCircuit(4)

print(f"Angles: {angles}")
print("Apply RZ rotations:")
for i, angle in enumerate(angles):
    qc_angles.rz(angle, i)
    print(f"  RZ({angle:.3f}) on qubit {i}")

# ============================================================================
# 8. LOOP BUILDING PATTERNS
# ============================================================================
print("\n8. COMMON LOOP PATTERNS")
print("-" * 60)

# Pattern 1: Entangle all adjacent pairs
qc_adj = QuantumCircuit(5)
print("Pattern 1: Entangle adjacent pairs")
for i in range(4):
    qc_adj.cx(i, i+1)
    print(f"  CX({i}, {i+1})")

# Pattern 2: Entangle to central qubit
qc_central = QuantumCircuit(5)
print("\nPattern 2: Entangle to central qubit")
center = 2
for i in range(5):
    if i != center:
        qc_central.cx(center, i)
        print(f"  CX({center}, {i})")

# Pattern 3: Create ring topology
qc_ring = QuantumCircuit(4)
print("\nPattern 3: Ring topology")
for i in range(4):
    qc_ring.cx(i, (i+1) % 4)
    print(f"  CX({i}, {(i+1)%4})")

# ============================================================================
# 9. LOOP WITH SIMULATION
# ============================================================================
print("\n9. LOOPS WITH SIMULATION AND FEEDBACK")
print("-" * 60)

simulator = AerSimulator()

print("Iteratively build and test circuit:")
for num_layers in range(1, 4):
    qc_test = QuantumCircuit(2, 2)
    
    # Build circuit with num_layers
    for layer in range(num_layers):
        qc_test.h([0, 1])
        qc_test.cx(0, 1)
    
    qc_test.measure([0, 1], [0, 1])
    
    # Simulate
    result = simulator.run(qc_test, shots=100).result()
    counts = result.get_counts()
    
    # Get entangled state counts
    entangled_states = counts.get('00', 0) + counts.get('11', 0)
    print(f"  {num_layers} layer(s): Entangled states: {entangled_states}/100")

# ============================================================================
# 10. PRACTICAL EXAMPLE: DEPTH-CONTROLLED CIRCUIT
# ============================================================================
print("\n10. PRACTICAL EXAMPLE: CIRCUIT DEPTH BUILDER")
print("-" * 60)

def build_circuit_with_depth(depth, num_qubits=3):
    """Build circuit with controlled depth"""
    qc = QuantumCircuit(num_qubits)
    
    for d in range(depth):
        # Single qubit rotations
        for q in range(num_qubits):
            qc.rx(np.pi / (depth + 1), q)
        
        # Two qubit interactions
        for q in range(num_qubits - 1):
            qc.cx(q, q + 1)
    
    return qc

print("Building circuits with different depths:")
for depth in [1, 2, 3]:
    circuit = build_circuit_with_depth(depth, 3)
    print(f"\nDepth {depth}:")
    print(f"  Circuit size: {circuit.size()}")
    print(f"  Circuit depth: {circuit.depth()}")

print("\n" + "=" * 60)
print("END OF SECTION 6.1")
print("=" * 60)
