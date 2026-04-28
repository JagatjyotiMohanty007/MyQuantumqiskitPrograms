"""Qiskit File 14: Measuring Qubits to Classical Bits

Module: qubit_measurements
Description:
    This module demonstrates various measurement techniques in quantum circuits.
    Measurement collapses quantum state to classical outcome, fundamental operation.

Measurement Fundamentals:
    
    What Is Measurement?
        - Projects quantum state onto basis vectors
        - Collapses superposition to classical bit (0 or 1)
        - Only way to extract classical information from quantum computer
        - Changes qubit state (destructive)
    
    Measurement Process:
        1. Qubit in superposition: α|0⟩ + β|1⟩
        2. Measurement performed
        3. Outcome: |0⟩ with probability |α|², or |1⟩ with probability |β|²
        4. State collapses to measured outcome
    
    Key Insight:
        - Cannot measure without affecting the qubit
        - No "peeking" at quantum state
        - Outcome is random (probabilistic)
        - Only statistics matter (need many shots)

Measurement Techniques:

1. Basic Single-Qubit Measurement (4A)
    
    Syntax:
        qc.measure(qubit_index, classical_bit_index)
    
    Example:
        qc = QuantumCircuit(1, 1)  # 1 qubit, 1 classical bit
        qc.h(0)                   # Superposition
        qc.measure(0, 0)          # Measure qubit 0 into classical bit 0
    
    Result:
        Measured superposition gives 50% |0⟩, 50% |1⟩
    
    Use Cases:
        - Simple circuits
        - Single qubit measurements
        - Testing basis states

2. measure_all() - Convenient Shortcut (4B)
    
    Syntax:
        qc.measure_all()
    
    What It Does:
        - Automatically adds classical bits (if not present)
        - Measures ALL qubits into classical register
        - Appends measurement instructions to circuit
    
    Example:
        qc = QuantumCircuit(3)  # 3 qubits, no classical bits
        qc.h(0)
        qc.x(1)
        qc.measure_all()        # Measures q0, q1, q2 into 3 classical bits
    
    Result:
        3 measurement outcomes in classical register
    
    Benefits:
        - Shorter code
        - Automatic register creation
        - Less error-prone
    
    Drawback:
        - Less control (all qubits measured)
        - Cannot measure subset

3. Selective Measurement (4C)
    
    Scenario:
        Circuit with 3 qubits but only interested in 2
    
    Strategy:
        qc = QuantumCircuit(3, 2)  # 3 qubits, 2 classical bits
        qc.h(0)
        qc.x(1)
        qc.h(2)
        qc.measure(0, 0)           # Only measure qubit 0 and 2
        qc.measure(2, 1)           # Skip qubit 1
    
    Result:
        Classical bits contain outcomes of qubits 0 and 2
        Qubit 1 measured and not recorded (wasted)
    
    Use Cases:
        - Specific qubit analysis
        - Reduced classical overhead
        - Partial state reconstruction
    
    Note:
        In real quantum computers, measurement is expensive
        Selective measurement can save resources

4. get_memory() - Shot-by-Shot Outcomes (4D)
    
    Standard Measurement:
        result.get_counts()  # Returns histogram: {'00': 500, '11': 524, ...}
    
    Shot-by-Shot Access:
        result.get_memory()  # Returns list of individual outcomes
    
    Example:
        qc = QuantumCircuit(2, 2)
        qc.h(0)
        qc.h(1)
        qc.measure([0, 1], [0, 1])
        result = simulator.run(qc, shots=10, memory=True).result()
        memory = result.get_memory()
        # memory = ['00', '11', '01', '10', '11', ...] (10 items)
    
    Information Provided:
        - Individual measurement for each shot
        - Shot order preserved
        - Can analyze temporal patterns
    
    Use Cases:
        - Debugging circuits
        - Analyzing individual shots (not ensemble)
        - Correlating consecutive shots
        - Real-time measurement feedback
    
    Note:
        memory=True increases result size significantly
        Use only when shot-by-shot info needed

Measurement Basis:
    
    Computational Basis (Z-basis):
        - Default measurement basis
        - Measures in |0⟩/|1⟩ states
        - Most common measurement
    
    X-basis Measurement:
        - First apply H gate, then measure
        - Measures in |+⟩/|-⟩ basis
        - Info along X-axis of Bloch sphere
    
    Y-basis Measurement:
        - Apply S† then H, then measure
        - Measures in |R⟩/|L⟩ (right/left) basis
        - Info along Y-axis
    
    Formula for Expectation Values:
        <X> = P(|0⟩) - P(|1⟩)  # After H-measure
        <Y> = P(|0⟩) - P(|1⟩)  # After S†-H-measure
        <Z> = P(|0⟩) - P(|1⟩)  # Direct measurement

Measurement Postulates (Core Principles):
    
    1. Observable: Hermitian operator (H = H†)
    2. Eigenvalues: Possible measurement outcomes
    3. Eigenstates: States with definite outcome
    4. Born Rule: P(outcome) = |<outcome|state⟩|²
    5. Collapse: After measurement, state = measured eigenstate
    6. Multiple measurements: Repeated measure of same state = same result

Important Properties:
    
    Destructive:
        - Measurement changes quantum state
        - Repeated measurements not independent
        - Must reset or re-prepare state
    
    Irreversible:
        - Cannot undo measurement
        - Superposition lost forever
        - Classical information is recorded
    
    Binary:
        - Two-level system (|0⟩ or |1⟩)
        - No "in-between" outcomes
        - Phase information lost
    
    Probabilistic:
        - Individual outcomes random
        - Statistics predictable
        - Need ensemble (multiple shots)
    
    No-Cloning:
        - Cannot copy unknown quantum state
        - Measurement reveals amplitude magnitudes
        - Phases cannot be extracted

Statistics Needed:
    
    Confidence in Probabilities:
        n = 1     shot  : ±100% error
        n = 10    shots : ±30% error
        n = 100   shots : ±10% error
        n = 1000  shots : ±3% error
        n = 10000 shots : ±1% error
    
    More shots = better statistics
    Trade-off: computation time vs accuracy

Practical Measurement Strategies:
    
    1. Quick test: 100-500 shots
    2. Development: 1000-2000 shots
    3. Publication: 10000+ shots
    4. Final hardware: 100000+ shots

Measurement in Error Correction:
    
    Error Detection:
        - Measure syndrome qubits (not data qubits)
        - Syndrome reveals error location
        - Data qubits remain protected
    
    Strategy:
        1. Measure syndrome → get error information
        2. Apply correction based on syndrome
        3. Data qubits remain coherent (until final measurement)

Requirements:
    - pip install qiskit qiskit-aer

Usage:
    python Qiskit14_Measurements.py

Key Takeaways:
    - Measurement is destructive and collapses superposition
    - Multiple measurement types serve different purposes
    - Statistics require sufficient shots
    - Basis choice determines what information extracted
    - Measurement is the bottleneck (limited on real hardware)
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
 
# Create simulator instance for all measurements
sim = AerSimulator()
 
# ══ 4A: Basic single-qubit measurement ═══════════════════════════════════
# Create circuit: 1 qubit, 1 classical bit
qc1 = QuantumCircuit(1, 1)
# Apply Hadamard to create superposition
qc1.h(0)
# Measure qubit 0 into classical bit 0
qc1.measure(0, 0)
# Print label and circuit diagram
print("=== 4A: Single Qubit Measurement ===")
print(qc1.draw(output='text'))
# Execute circuit 1000 times and get counts
counts1 = sim.run(qc1, shots=1000).result().get_counts()
# Print measurement distribution
print("Counts:", counts1)
 
# ══ 4B: measure_all() – convenient shortcut ═════════════════════════════
# Create circuit with 3 qubits but NO classical bits initially
qc2 = QuantumCircuit(3)
# Apply Hadamard to qubit 0
qc2.h(0)
# Apply X (NOT) gate to qubit 1 (flips |0⟩ to |1⟩)
qc2.x(1)
# measure_all() is a convenience function that:
# - Adds classical bits automatically (3 bits for 3 qubits)
# - Measures all qubits into classical bits
qc2.measure_all()
print("\n=== 4B: measure_all() ===")
print(qc2.draw(output='text'))
# Run 500 times
counts2 = sim.run(qc2, shots=500).result().get_counts()
# Print results
print("Counts:", counts2)
 
# ══ 4C: Selective measurement (measure only some qubits) ═══════════════╗
# Create circuit: 3 qubits but only 2 classical bits
# - Can measure subset of qubits
# - Saves classical register space and measurements
qc3 = QuantumCircuit(3, 2)
# Apply Hadamard to qubit 0
qc3.h(0)
# Apply X (flip) to qubit 1
qc3.x(1)
# Apply Hadamard to qubit 2
qc3.h(2)
# Only measure qubits 0 and 2; skip measuring qubit 1
qc3.measure(0, 0)  # Measure q0 into c0
qc3.measure(2, 1)  # Measure q2 into c1 (not q1!)
print("\n=== 4C: Selective Measurement (qubits 0 & 2 only) ===")
print(qc3.draw(output='text'))
# Run 500 times
counts3 = sim.run(qc3, shots=500).result().get_counts()
# Print results (only outcomes from q0 and q2 appear)
print("Counts:", counts3)
 
# ══ 4D: get_memory() – shot-by-shot outcomes ═════════════════════════════
# Create circuit: 2 qubits, 2 classical bits
qc4 = QuantumCircuit(2, 2)
# Apply Hadamard to both qubits (superposition on both)
qc4.h(0)
qc4.h(1)
# Measure both qubits
qc4.measure([0, 1], [0, 1])
# memory=True tells simulator to save individual shot results
# Instead of just counts dictionary, can access each shot
result4 = sim.run(qc4, shots=10, memory=True).result()
# Get_memory() returns list of outcomes for each shot
# Example: ['00', '11', '01', '10', ...] (10 items total)
memory = result4.get_memory()
print("\n=== 4D: Individual Shot Memory (10 shots) ===")
# Print each shot outcome with shot number
for i, shot in enumerate(memory):
    print(f"  Shot {i+1}: {shot}")