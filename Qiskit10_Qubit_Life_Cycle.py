"""Qiskit File 10: Qubit Life Cycle

Module: qubit_lifecycle
Description:
    This module demonstrates the complete lifecycle of qubits and introduces entanglement.
    Shows how qubits progress from creation, manipulation, to measurement.

Qubit Lifecycle Stages:
    
    1. CREATION:
       - Qubits created implicitly when QuantumCircuit is defined
       - Number of qubits specified in QuantumCircuit(n_qubits, n_classical_bits)
       - All qubits initialized to |0⟩ state
       - No explicit creation needed
    
    2. SUPERPOSITION (optional):
       - Apply Hadamard gate: |0⟩ → (|0⟩+|1⟩)/√2
       - Qubit exists in multiple states simultaneously
       - Cannot be measured without collapse
    
    3. ENTANGLEMENT (multi-qubit):
       - Apply CNOT (CX) gate between qubits
       - Creates strong correlation between qubits
       - Measuring one qubit instantly affects the other
       - Non-local quantum correlation
    
    4. MEASUREMENT:
       - Forces qubit to choose: |0⟩ or |1⟩
       - Collapses superposition to classical bit
       - Outcome stored in classical register
       - Probability = |amplitude|²
    
    5. DESTRUCTION (implicit):
       - After measurement results extracted
       - Qubit state discarded
       - Can run circuit again for new ensemble

Entanglement Explained:
    
    Bell State |Φ+⟩ = (|00⟩+|11⟩)/√2
    
    Properties:
        - If measure qubit 0 and get |0⟩, then qubit 1 MUST be |0⟩
        - If measure qubit 0 and get |1⟩, then qubit 1 MUST be |1⟩
        - Correlation is 100% (perfect)
        - At measurement time, choice is random
        - No faster-than-light communication (cannot be exploited)

Creating Bell State:
    qc.h(0)           # Create superposition on qubit 0
    qc.cx(0, 1)       # CNOT: entangle qubits 0 and 1

Measurement Results:
    - 50% get |00⟩ (both measure as 0)
    - 50% get |11⟩ (both measure as 1)
    - Never |01⟩ or |10⟩ (qubits must agree)

Quantum Advantage:
    - Single classical bit: 2 states
    - n Entangled qubits: correlations impossible classically
    - Foundation for quantum algorithms (Shor's, Grover's)

Requirements:
    - pip install qiskit qiskit-aer

Usage:
    python Qiskit10_Qubit_Life_Cycle.py

Key Concepts:
    - Qubits are created, manipulated, measured
    - Superposition + Entanglement = Quantum Power
    - Entanglement is the key resource for quantum computers
"""

# Import QuantumCircuit for building quantum circuits
from qiskit import QuantumCircuit
# Import AerSimulator for executing circuits
from qiskit_aer import AerSimulator

# Create a quantum circuit with 2 qubits and 2 classical bits
# STAGE 1: CREATION - Qubits implicitly created and initialized to |0⟩
qc = QuantumCircuit(2, 2)

# STAGE 2: SUPERPOSITION - Optional: put qubits in superposition

# Apply Hadamard gate to qubit 0
# Effect: |0⟩ → (|0⟩ + |1⟩)/√2 (creates superposition on qubit 0)
# Qubit 0 now in equal superposition
qc.h(0)

# STAGE 3: ENTANGLEMENT - Create correlation between qubits

# Apply CNOT (CX) gate to entangle qubits 0 and 1
# - Control: qubit 0 (in superposition)
# - Target: qubit 1 (starts in |0⟩)
# Effect: If qubit 0 becomes |0⟩, qubit 1 stays |0⟩
#         If qubit 0 becomes |1⟩, qubit 1 flips to |1⟩
# Result: Bell state (|00⟩ + |11⟩)/√2 (perfectly correlated)
qc.cx(0, 1)

# STAGE 4: MEASUREMENT - Collapse quantum states to classical bits

# Measure both qubits and store results in classical register
# - [0, 1]: measure qubits 0 and 1
# - [0, 1]: store results in classical bits 0 and 1
# Effect: Forces qubits to choose: each becomes |0⟩ or |1⟩
# Due to entanglement: always get |00⟩ or |11⟩ (never |01⟩ or |10⟩)
qc.measure([0, 1], [0, 1])

# Create simulator for executing the circuit
sim = AerSimulator()

# Execute circuit with 1000 shots
# - Runs circuit 1000 times to build statistical distribution
# - Each run produces one measurement outcome
# - Returns Job object
result = sim.run(qc, shots=1000).result()

# Get measurement counts showing entanglement
# Expected output: {'00': ~500, '11': ~500} (always same value, never different)
# This proves entanglement: measuring one qubit determines the other
print("Entangled Results:", result.get_counts())