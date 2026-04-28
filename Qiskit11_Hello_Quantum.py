"""Qiskit File 11: Hello Quantum - First Quantum Circuit

Module: hello_quantum
Description:
    This is the quantum version of "Hello World" - your first quantum circuit!
    Creates a simple circuit with Hadamard gate and measurement, demonstrating
    the fundamental workflow of quantum computing.

What This Program Does:
    1. Creates a quantum circuit with 1 qubit and 1 classical bit
    2. Applies Hadamard (H) gate to put qubit in superposition
    3. Measures qubit and stores result in classical bit
    4. Visualizes the circuit in ASCII art
    5. Simulates on Aer simulator for 1024 shots
    6. Displays the measurement counts showing 50%-50% distribution

Circuit Diagram (ASCII):
       ┌───────┐
    q: │ H └M└
       └───────┐
    c: ╮ 0 ╲
       ╰───────┛

Key Concepts:
    
    Hadamard Gate (H):
        - Creates equal superposition of |0⟩ and |1⟩
        - Formula: H|0⟩ = (|0⟩ + |1⟩)/√2
        - Probability: 50% measure |0⟩, 50% measure |1⟩
    
    Superposition:
        - Qubit is both |0⟩ AND |1⟩ before measurement
        - Described by wave function or state vector
        - Only resolved when measured (collapses to one state)
    
    Measurement:
        - Forces qubit to choose: |0⟩ or |1⟩
        - Result stored in classical bit
        - Registers in classical register

Steps Explained:
    
    Step 1: Create Circuit
        qc = QuantumCircuit(1, 1)
        - 1 quantum bit (qubit)
        - 1 classical bit
    
    Step 2: Apply Hadamard
        qc.h(0)  # H gate on qubit 0
        - Puts qubit in superposition
        - Equal amplitudes for |0⟩ and |1⟩
    
    Step 3: Measure
        qc.measure(0, 0)  # measure qubit 0 into classical bit 0
        - Collapses superposition
        - Stores outcome in classical register
    
    Step 4: Visualize
        qc.draw(output='text')
        - Shows circuit as ASCII art
        - Useful for understanding circuit structure
    
    Step 5: Simulate
        simulator = AerSimulator()
        - Create local quantum simulator
    
    Step 6: Run
        job = simulator.run(qc, shots=1024)
        - Execute circuit 1024 times
        - Collect ensemble statistics
    
    Step 7: Results
        counts = result.get_counts()
        - Dictionary of outcomes: {'0': ~512, '1': ~512}
        - Shows 50%-50% distribution

Statistical Results:
    
    With 1024 shots and fair superposition:
        - Expected: 512 counts of |0⟩, 512 counts of |1⟩
        - Actual: ~512 each (quantum randomness)
        - Larger shot count → tighter statistics

Why This Matters:
    - Demonstrates measurement creates randomness
    - Shows quantum state visualization
    - Proves superposition exists (50%-50% not biased)
    - Foundation for more complex algorithms

Next Steps:
    - Modify qubit count (multiple qubits, more complex superpositions)
    - Add more gates before measurement
    - Explore entanglement with multi-qubit gates
    - Build actual quantum algorithms

Requirements:
    - pip install qiskit qiskit-aer

Usage:
    python Qiskit11_Hello_Quantum.py

Troubleshooting:
    - ModuleNotFoundError: qiskit → install dependencies
    - If counts not 50%-50%: that's normal (quantum randomness)
    - Very skewed (e.g., 90%-10%)? Might need more shots for statistics
"""

from qiskit import QuantumCircuit          # Core circuit builder class
from qiskit_aer import AerSimulator        # Local quantum simulator backend
 
# Step 1: Create a quantum circuit with 1 qubit and 1 classical bit
# - First parameter: number of quantum bits (qubits) = 1
# - Second parameter: number of classical bits for measurement = 1
qc = QuantumCircuit(1, 1)

# Alternative syntax for creating multiple qubits:
# qc = QuantumCircuit(3, 3)  # Creates 3 qubits and 3 classical bits

# Step 2: Apply Hadamard gate to qubit 0
# - H gate creates superposition: |0⟩ → (|0⟩ + |1⟩)/√2
# - Qubit is in both |0⟩ AND |1⟩ simultaneously
# - Measurement will collapse to |0⟩ or |1⟩ with 50% chance each
qc.h(0)

# Alternative: Apply H gate to multiple qubits:
# qc.h([0, 1, 2])  # Apply Hadamard to qubits 0, 1, 2 in parallel
 
# Step 3: Measure qubit 0 → store result in classical bit 0
# - First parameter: qubit index to measure (0)
# - Second parameter: classical bit index to store result (0)
# - Collapse superposition to definite classical state (0 or 1)
qc.measure(0, 0)
 
# Alternative: Measure multiple qubits into classical bits
# qc.measure(0, 0)  # Measure qubit 0 into classical bit 0
# qc.measure(1, 1)  # Measure qubit 1 into classical bit 1
# qc.measure(2, 2)  # Measure qubit 2 into classical bit 2

# Step 4: Print the circuit diagram in ASCII art
# - draw() method returns circuit visualization
# - output='text' formats as ASCII text
# - Useful for understanding circuit structure before execution
print("=== Quantum Circuit ===")
print(qc.draw(output='text'))
 
# Step 5: Run the circuit on Aer local simulator
# - Create AerSimulator object instance
simulator = AerSimulator()

# Execute circuit with specified parameters
# - qc: the quantum circuit to run
# - shots=1024: run circuit 1024 times for statistical collection
# Returns Job object representing the submitted task
job = simulator.run(qc, shots=1024)

# Extract Results object from Job
# - Blocking call: waits for simulation to complete
# - Contains measurement data and metadata
result = job.result()
 
# Step 6: Extract and display the measurement counts
# - get_counts() returns dictionary of {outcome: count}
# - Keys are bit strings ('0' or '1')
# - Values are how many times each outcome occurred
counts = result.get_counts()

# Print results header
print("\n=== Measurement Results (1024 shots) ===")
# Print the full counts dictionary
# Example output: {'0': 512, '1': 512} (approximately equal for fair superposition)
print(counts)

# Extract specific count for |0⟩ outcome
# .get('0', 0) returns count for '0', or 0 if '0' not in dictionary
print(f"  '0' count: {counts.get('0', 0)}")

# Extract specific count for |1⟩ outcome
# .get('1', 0) returns count for '1', or 0 if '1' not in dictionary
print(f"  '1' count: {counts.get('1', 0)}")
