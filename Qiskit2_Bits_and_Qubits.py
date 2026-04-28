"""Qiskit File 2: Bits and Qubits

Module: qiskit_bits_and_qubits
Description:
    This module demonstrates the creation and measurement of classical bits and quantum qubits.
    Shows the fundamental difference between classical bits (deterministic: 0 or 1) 
    and quantum qubits (probabilistic: can be both 0 and 1 via superposition).

Concepts:
    - QuantumCircuit: container for quantum gates and operations
    - Hadamard gate (H): creates equal superposition
    - Measurement: collapses qubit to classical bit
    - AerSimulator: quantum circuit simulator
    - Probability distribution: measurement outcomes from multiple shots

Requirements:
    - pip install qiskit qiskit-aer

Usage:
    python Qiskit2_Bits_and_Qubits.py

Key Formulas:
    H gate: |0⟩ → (|0⟩ + |1⟩)/√2  # equal superposition

Expected Output:
    Measurement outcomes showing approximately 50% |0⟩ and 50% |1⟩
"""

# Import QuantumCircuit class for building quantum circuits
from qiskit import QuantumCircuit
# Import AerSimulator for simulating quantum circuits on classical computer
from qiskit_aer import AerSimulator

# Create a quantum circuit object:
# - Parameter 1: number of qubits (1 qubit)
# - Parameter 2: number of classical bits (1 classical bit for measurement result)
qc = QuantumCircuit(1, 1)

# Apply Hadamard gate to qubit 0:
# - Transforms qubit from |0⟩ to (|0⟩ + |1⟩)/√2 (superposition)
# - Qubit is in both |0⟩ AND |1⟩ simultaneously
# - Measurement will collapse to |0⟩ or |1⟩ with 50% probability each
qc.h(0)

# Add measurement instruction to circuit:
# - Measure qubit 0 (first argument: qubit index)
# - Store result in classical bit 0 (second argument: classical bit index)
# - Measurement collapses superposition to classical bit (0 or 1)
qc.measure(0, 0)

# Create an AerSimulator object for simulating quantum circuits
# Simulator runs on classical computer, allows testing before real hardware
simulator = AerSimulator()

# Execute circuit on simulator:
# - qc: the quantum circuit to run
# - shots=1: run the circuit only 1 time
# Returns a Job object representing the submitted task
job = simulator.run(qc, shots=1)

# Get the result object from the job
# Result contains measurement outcomes and other execution data
result = job.result()

# Get measurement counts as dictionary: {'0': count, '1': count, ...}
# Prints which outcome occurred (since we only did 1 shot, will be '0' or '1'')
print("Measurement:", result.get_counts())