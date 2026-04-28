"""Qiskit File 9: Quantum Circuit Flow

Module: circuit_flow
Description:
    This module demonstrates the fundamental workflow for quantum circuits:
    
    CREATE → APPLY GATES → MEASURE
    
    This three-step process is the foundation of all quantum programs.

Circuit Lifecycle:
    
    1. CREATE:
       - Define number of qubits and classical bits
       - Qubits initialized to |0⟩ state
       - Ready for gate operations
    
    2. APPLY GATES:
       - Apply quantum gates to qubits
       - Single-qubit: H, X, Y, Z, S, T, Rx, Ry, Rz
       - Multi-qubit: CX, CCX, SWAP, etc.
       - Each gate transforms quantum state
       - Order matters (non-commutative operations)
    
    3. MEASURE:
       - Collapse quantum state to classical bit
       - Forced to choose: |0⟩ or |1⟩
       - Probability determined by state amplitudes
       - Repeated measurement gives distribution

Example Flow (Superposition):
    |0⟩ → [H-gate] → (|0⟩+|1⟩)/√2 → [Measure] → {0: 50%, 1: 50%}

ExecutionOn Simulator:
    1. Build circuit
    2. Create simulator (AerSimulator)
    3. Run circuit with shots (number of repetitions)
    4. Extract results (counts dictionary)
    5. Analyze outcomes

Concepts:
    - Quantum state: superposition before measurement
    - Determinism: gates are deterministic (same input → same transformation)
    - Probabilism: measurement outcomes are probabilistic
    - Shots: multiple runs give statistical distribution
    - Counts: result dictionary {measured_value: count}

Why Measure is Destructive:
    - Measurement collapses superposition
    - After measurement: qubit is fixed (|0⟩ or |1⟩)
    - Cannot "peek" at quantum state without measurement
    - This is core principle of quantum mechanics

Requirements:
    - pip install qiskit qiskit-aer

Usage:
    python Qiskit9_Quantum_Circuit_Flow.py

Expected Output:
    Counts showing distribution near 50%-50% for superposition
"""

# Import QuantumCircuit class for building circuits
from qiskit import QuantumCircuit
# Import AerSimulator for simulating circuits
from qiskit_aer import AerSimulator

# STEP 1: CREATE - Initialize quantum circuit with 1 qubit, 1 classical bit
# Qubit starts in |0⟩ state (default initialization)
# Classical bit ready to store measurement result
qc = QuantumCircuit(1, 1)

# STEP 2: APPLY GATES - Prepare the quantum state

# Apply Hadamard gate to qubit 0
# Effect: |0⟩ → (|0⟩ + |1⟩)/√2 (equal superposition)
# Qubit now simultaneously in both |0⟩ AND |1⟩ states
qc.h(0)

# STEP 3: MEASURE - Collapse superposition to classical bit

# Measure qubit 0 and store result in classical bit 0
# Effect: Collapses superposition to either |0⟩ or |1⟩
# Each outcome has 50% probability due to equal superposition
qc.measure(0, 0)

# Create AerSimulator for executing the circuit
# Simulator runs on classical computer (no quantum hardware needed)
sim = AerSimulator()

# Execute circuit on simulator
# - qc: the quantum circuit to run
# - shots=100: run the circuit 100 times to collect statistics
# Returns Job object representing the submitted task
result = sim.run(qc, shots=100).result()

# Extract measurement results
# get_counts() returns dictionary of outcomes and their counts
# Example: {'0': 47, '1': 53} (47 measure 0, 53 measure 1)
print("Counts:", result.get_counts())