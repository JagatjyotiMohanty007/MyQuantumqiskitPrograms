"""Qiskit File 4: Comments and DocStrings

Module: comments_and_docstrings
Description:
    This module demonstrates proper documentation practices in Python and Qiskit.
    Shows the difference between comments (developer notes) and docstrings (API documentation).

Concepts:
    - Single-line comments: # for inline explanations
    - Multi-line comments: # for paragraph-style notes
    - Docstrings: """ """ for function/module documentation
    - PEP 257: Python docstring conventions
    - Help system: docstrings make Python's help() function work

Docstring Best Practices:
    - Always document the purpose of functions
    - Include description of steps/algorithm
    - Specify parameters, return values, and exceptions
    - Add usage examples when helpful
    - Keep docstrings accurate and up-to-date

Requirements:
    - pip install qiskit qiskit-aer

Usage:
    python Qiskit4_Comments_and_DocStrings.py
    python -c "from Qiskit4_Comments_and_DocStrings import measure_qubit; help(measure_qubit)"
"""

# Import QuantumCircuit class from qiskit package
from qiskit import QuantumCircuit
# Import AerSimulator class for quantum circuit simulation
from qiskit_aer import AerSimulator

# Define function measure_qubit() with comprehensive docstring
def measure_qubit():
    """
    Demonstrates measurement of a single qubit.
    
    This docstring explains the function purpose (for documentation).
    Triple quotes allow multi-line documentation.

    Algorithm Steps:
    1. Create quantum circuit with 1 qubit
    2. Apply Hadamard gate (creates superposition)
    3. Measure the qubit (collapses to |0⟩ or |1⟩)
    """

    # Create quantum circuit: 1 qubit, 1 classical bit
    # All qubits start in |0⟩ state by default
    qc = QuantumCircuit(1, 1)

    # Apply Hadamard gate to qubit 0
    # This creates equal superposition: (|0⟩ + |1⟩)/√2
    qc.h(0)  # Put qubit in superposition
    
    # Add measurement instruction
    # Measurement will collapse superposition to classical bit
    qc.measure(0, 0)

    # Create AerSimulator object for running circuits
    simulator = AerSimulator()
    
    # Execute circuit on simulator with default settings
    result = simulator.run(qc).result()

    # Extract and return measurement counts dictionary
    return result.get_counts()

# Entry point guard: only execute when script is run directly
if __name__ == "__main__":
    # Call measure_qubit function and print measurement results
    print(measure_qubit())