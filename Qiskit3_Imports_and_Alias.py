"""Qiskit File 3: Imports and Aliases

Module: imports_and_aliases
Description:
    This module demonstrates best practices for importing Qiskit libraries and using aliases.
    Shows how to use shorter aliases to make code more readable and reduce typing.

Concepts:
    - Module imports: full library import
    - From imports: importing specific classes
    - Aliases: assigning shorter names to imports
    - Code readability: using meaningful abbreviations

Import Patterns:
    - import qiskit as qk: full Qiskit library
    - from qiskit import QuantumCircuit as QC: specific class with alias
    - from qiskit_aer import AerSimulator as Simulator: simulator with alias

Requirements:
    - pip install qiskit qiskit-aer

Usage:
    python Qiskit3_Imports_and_Alias.py

Best Practices:
    - Use descriptive aliases (QC for QuantumCircuit, not QC for QubitCircuit)
    - Keep aliases short but clear
    - Maintain consistency across your codebase
"""

# Import full qiskit library and give it short alias 'qk'
# Usage: qk.QuantumCircuit(...) instead of qiskit.QuantumCircuit(...)
import qiskit as qk

# Import specific class and give it alias
# QC is alias for QuantumCircuit - shorter to type and read
from qiskit import QuantumCircuit as QC

# Import specific class and give it alias
# Simulator is shorter than AerSimulator - improves readability
from qiskit_aer import AerSimulator as Simulator

# Create quantum circuit using the alias QC
# - 1 qubit and 1 classical bit
# Using alias makes code more concise
qc = QC(1, 1)

# Apply Hadamard gate to qubit 0 (create superposition)
qc.h(0)

# Measure qubit 0 into classical bit 0
qc.measure(0, 0)

# Create simulator object using Simulator alias (shorter than AerSimulator)
sim = Simulator()

# Run circuit 10 times (10 shots) and get the result object
# .result() extracts Results object from Job object
result = sim.run(qc, shots=10).result()

# Print measurement counts as dictionary
# Example output: {'0': 5, '1': 5} (shows count for each outcome)
print("Counts:", result.get_counts())