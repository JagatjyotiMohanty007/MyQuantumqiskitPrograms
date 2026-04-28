"""Qiskit File 5: Program Structure

Module: program_structure
Description:
    This module demonstrates the standard structure for a complete Qiskit quantum program.
    Shows how to organize code into functions, separate concerns, and follow Python conventions.

Program Structure:
    1. Imports: Load required libraries
    2. Function definitions: Modular code blocks
    3. Main section: Orchestrate the program flow
    4. Entry point: if __name__ == "__main__"

Key Functions:
    - create_circuit(): Builds and returns the quantum circuit
    - run_circuit(qc): Executes circuit on simulator and returns results

Concepts:
    - Modular design: separate circuit creation from execution
    - Transpilation: optimize circuit for specific backend
    - Reusable functions: make code more maintainable
    - Main guard: allows module to be imported without running

Workflow:
    Circuit Creation → Transpilation → Execution → Result Processing

Requirements:
    - pip install qiskit qiskit-aer

Usage:
    python Qiskit5_Program_Structure.py

Best Practices:
    - Keep functions small and focused
    - Use descriptive function names
    - Return data instead of just printing
    - Document function purposes with docstrings
"""

# Import QuantumCircuit and transpile function from qiskit
# transpile: optimizes circuits for specific backends
from qiskit import QuantumCircuit, transpile
# Import simulator for executing circuits
from qiskit_aer import AerSimulator

# Function 1: Create quantum circuit
# Separated from execution for modularity and reusability
def create_circuit():
    # Create circuit: 1 qubit, 1 classical bit
    qc = QuantumCircuit(1, 1)
    # Apply Hadamard gate (creates superposition)
    qc.h(0)
    # Add measurement instruction
    qc.measure(0, 0)
    # Return the circuit object for use in other functions
    return qc

# Function 2: Execute quantum circuit and get results
# Takes circuit as input parameter (dependency injection pattern)
def run_circuit(qc):
    # Create simulator object for running circuits locally
    simulator = AerSimulator()

    # Transpile circuit for the simulator backend:
    # - Optimizes circuit for simulator capabilities
    # - Converts gates to native gates if needed
    compiled = transpile(qc, simulator)

    # Execute compiled circuit on simulator:
    # - qc: the circuit to run
    # - shots=100: run circuit 100 times to get statistics
    job = simulator.run(compiled, shots=100)
    
    # Extract Results object from Job
    result = job.result()

    # Get measurement counts as dictionary
    # Returns: {'0': count, '1': count}
    return result.get_counts()

# Entry point guard: execute only when script is run directly
if __name__ == "__main__":
    # Step 1: Create the quantum circuit using dedicated function
    circuit = create_circuit()
    
    # Step 2: Execute the circuit and get measurement counts
    counts = run_circuit(circuit)

    # Step 3: Display results to user
    print("Result:", counts)