"""
Section 9: 20 Quantum Gates
File 44: Gates in Practice - Building Algorithms
Author: Qiskit Learning Path
Description: Using quantum gates to build real algorithms.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 9.2: GATES IN PRACTICE")
print("=" * 60)

# ============================================================================
# 1. BELL STATES (USING H AND CNOT)
# ============================================================================
print("\n1. BELL STATES")
print("-" * 60)

def create_bell_state(variant=0):
    """Create Bell state using H and CX"""
    qc = QuantumCircuit(2, 2, name=f'Bell_0{variant}')
    
    if variant == 0:  # |Φ+⟩
        qc.h(0)
        qc.cx(0, 1)
    elif variant == 1:  # |Φ-⟩
        qc.x(1)
        qc.h(0)
        qc.cx(0, 1)
    elif variant == 2:  # |Ψ+⟩
        qc.x(0)
        qc.h(0)
        qc.cx(0, 1)
    elif variant == 3:  # |Ψ-⟩
        qc.x(0)
        qc.x(1)
        qc.h(0)
        qc.cx(0, 1)
    
    return qc

# Create all four Bell states
for i in range(4):
    bell = create_bell_state(i)
    print(f"Bell state {i}: {bell.size()} gates")

# ============================================================================
# 2. GHZ STATE (USING H AND CNOT)
# ============================================================================
print("\n2. GHZ STATE")
print("-" * 60)

def create_ghz(n_qubits):
    """Create n-qubit GHZ state: (|0...0⟩ + |1...1⟩)/√2"""
    qc = QuantumCircuit(n_qubits, name='GHZ')
    qc.h(0)
    for i in range(n_qubits - 1):
        qc.cx(i, i+1)
    return qc

ghz = create_ghz(4)
print(f"4-qubit GHZ state: {ghz.size()} gates")
print(ghz)

# ============================================================================
# 3. SUPERPOSITION (USING H)
# ============================================================================
print("\n3. EQUAL SUPERPOSITION")
print("-" * 60)

qc_super = QuantumCircuit(3, name='Superposition')
qc_super.h(range(3))

print(f"3-qubit superposition: (|0⟩ + |1⟩)^3/√8")
print(f"Circuit: {qc_super.size()} gates")

# ============================================================================
# 4. DEUTSCH ALGORITHM (H, ORACLE, H)
# ============================================================================
print("\n4. DEUTSCH ALGORITHM")
print("-" * 60)

def deutsch_algorithm(balanced=True):
    """Simple Deutsch algorithm"""
    qc = QuantumCircuit(2, 1, name='Deutsch')
    
    # Prepare |−⟩
    qc.x(1)
    qc.h([0, 1])
    
    # Oracle (balanced: CNOT, constant: identity)
    if balanced:
        qc.cx(0, 1)
    
    # Measurement basis
    qc.h(0)
    qc.measure(0, 0)
    
    return qc

deutsch = deutsch_algorithm(balanced=True)
print(f"Deutsch algorithm (balanced): {deutsch.size()} gates")

# ============================================================================
# 5. ALTERNATING PAULI PATTERN
# ============================================================================
print("\n5. ALTERNATING PATTERN")
print("-" * 60)

def alternating_pauli(n_qubits):
    """Alternate X and Z gates"""
    qc = QuantumCircuit(n_qubits)
    
    for q in range(n_qubits):
        if q % 2 == 0:
            qc.x(q)
        else:
            qc.z(q)
    
    return qc

alt = alternating_pauli(5)
print(f"Alternating Pauli pattern on 5 qubits")

# ============================================================================
# 6. QUANTUM PHASE ESTIMATION PATTERN
# ============================================================================
print("\n6. PHASE ESTIMATION PATTERN")
print("-" * 60)

def phase_estimation_pattern(n_counting, n_work):
    """Simple phase estimation circuit pattern"""
    qc = QuantumCircuit(n_counting + n_work)
    
    # Superposition on counting qubits
    qc.h(range(n_counting))
    
    # Controlled unitaries (simplified)
    for c in range(n_counting):
        qc.cz(c, n_counting)
    
    return qc

pe = phase_estimation_pattern(3, 1)
print(f"Phase estimation pattern: {pe.size()} gates")

# ============================================================================
# 7. AMPLITUDE AMPLIFICATION (H, PHASE, H)
# ============================================================================
print("\n7. AMPLITUDE AMPLIFICATION")
print("-" * 60)

def amplitude_amplification_step(qc, target_qubit):
    """Single amplitude amplification step"""
    n = qc.num_qubits
    
    # Apply Z gates for phase flip
    for q in range(n):
        qc.z(q)
    
    # Diffusion operator
    for q in range(n):
        qc.h(q)
    for q in range(n):
        qc.x(q)
    qc.h(n-1)
    for q in range(n):
        qc.x(q)
    for q in range(n):
        qc.h(q)
    
    return qc

# ============================================================================
# 8. ENTANGLEMENT CIRCUIT
# ============================================================================
print("\n8. ENTANGLEMENT CIRCUIT")
print("-" * 60)

def entanglement_circuit(n_qubits, topology='linear'):
    """Create entanglement with different topologies"""
    qc = QuantumCircuit(n_qubits)
    
    # Initial superposition
    qc.h(range(n_qubits))
    
    if topology == 'linear':
        # Linear chain
        for i in range(n_qubits - 1):
            qc.cx(i, i+1)
    elif topology == 'ring':
        # Ring topology
        for i in range(n_qubits):
            qc.cx(i, (i+1) % n_qubits)
    elif topology == 'star':
        # Star topology
        for i in range(1, n_qubits):
            qc.cx(0, i)
    
    return qc

lin_ent = entanglement_circuit(4, 'linear')
print(f"Linear entanglement: {lin_ent.size()} gates")

# ============================================================================
# 9. MEASUREMENT AND VERIFICATION  
# ============================================================================
print("\n9. CIRCUIT VERIFICATION")
print("-" * 60)

simulator = AerSimulator()

# Create and measure Bell state
bell_qc = create_bell_state(0)
bell_qc.measure([0,1], [0,1])

result = simulator.run(bell_qc, shots=100).result()
counts = result.get_counts()

print("Bell state measurements (100 shots):")
for outcome, count in sorted(counts.items()):
    print(f"  {outcome}: {count}")

# ============================================================================
# 10. GATE COMBINATIONS AND OPTIMIZATION
# ============================================================================
print("\n10. GATE OPTIMIZATION EXAMPLE")
print("-" * 60)

def create_circuit_standard(n_qubits):
    """Standard circuit creation"""
    qc = QuantumCircuit(n_qubits)
    for q in range(n_qubits):
        qc.h(q)
        qc.z(q)
        qc.h(q)
    return qc

def create_circuit_optimized(n_qubits):
    """Optimized: HZH = X"""
    qc = QuantumCircuit(n_qubits)
    for q in range(n_qubits):
        qc.x(q)  # Equivalent to H-Z-H
    return qc

# Compare
standard = create_circuit_standard(3)
optimized = create_circuit_optimized(3)

print(f"Standard circuit: {standard.size()} gates")
print(f"Optimized circuit: {optimized.size()} gates")
print(f"Savings: {standard.size() - optimized.size()} gates")

print("\n" + "=" * 60)
print("END OF SECTION 9.2")  
print("=" * 60)
