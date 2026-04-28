"""Qiskit File 7: Quantum Data Types

Module: quantum_data_types
Description:
    This module introduces Qiskit's quantum data structures:
    - QuantumRegister: collection of qubits
    - ClassicalRegister: collection of classical bits
    - QuantumCircuit: container for quantum operations

Quantum Data Structures:
    
    QuantumRegister:
        - Holds multiple qubits together
        - Named collection for organization
        - Access via indexing: qreg[0], qreg[1]
        - All qubits start in |0⟩ state
    
    ClassicalRegister:
        - Holds measurement results (classical bits)
        - Stores 0 or 1, never in superposition
        - Access via indexing: creg[0], creg[1]
    
    QuantumCircuit:
        - Container that combines quantum and classical registers
        - Tracks gate operations in sequence
        - Can be visualized and executed

Concepts:
    - Register naming: helps track roles (data_qr, ancilla_qr)
    - Multi-register circuits: different qubit types
    - State management: operations change quantum state
    - Measurements: map quantum states to classical bits

Common Operations:
    - Hadamard gate (H): creates superposition
    - CNOT/CX gate: creates entanglement
    - Measurement: collapses quantum state to classical

Requirements:
    - pip install qiskit qiskit-aer

Usage:
    python Qiskit7_Quantum_Data_Types.py
"""

# Import quantum data structure classes from qiskit
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

# Create a QuantumRegister with 2 qubits
# - Parameter 1: number of qubits (2 qubits)
# - Parameter 2 (name): optional naming for the register (named 'q')
qreg = QuantumRegister(2, name="q")

# Create a ClassicalRegister with 2 classical bits
# - Parameter 1: number of classical bits (2 bits)
# - Parameter 2 (name): optional naming for the register (named 'c')
creg = ClassicalRegister(2, name="c")

# Create a QuantumCircuit combining the registers
# - Combines qubits and classical bits into single circuit
# - Operations on circuit affect both quantum and classical parts
qc = QuantumCircuit(qreg, creg)

# Apply Hadamard gate to qubit index 0 in the quantum register
# - qreg[0] selects the first qubit from the register
# - Creates superposition on that qubit
qc.h(qreg[0])

# Apply CNOT (CX) gate to entangle two qubits
# - First argument (qreg[0]): control qubit (must be |1⟩ to flip target)
# - Second argument (qreg[1]): target qubit (flipped if control is |1⟩)
# - Creates entanglement between qubits
qc.cx(qreg[0], qreg[1])

# Add measurement instruction to circuit
# - First argument (qreg): measure both qubits in the quantum register
# - Second argument (creg): store results in classical register
# - Collapses quantum states to classical bits
qc.measure(qreg, creg)

# Print the circuit in ASCII text format
# Shows registers, gates, and measurement operations visually
print(qc)