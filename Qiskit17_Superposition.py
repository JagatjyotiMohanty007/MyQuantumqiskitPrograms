"""Qiskit File 17: Superposition and Probability Distributions

Module: superposition_and_probabilities
Description:
    This module explores superposition - the key quantum mechanical principle
    that enables quantum computing. Shows how superposition creates probability
    distributions and exponential state space growth.

What Is Superposition?
    
    Classical State:
        - Bit is either 0 or 1 (definite)
        - Cannot be in both states simultaneously
        - Deterministic (no ambiguity)
    
    Quantum Superposition:
        - Qubit is both 0 AND 1 (before measurement)
        - Described by amplitudes: α|0⟩ + β|1⟩
        - Measurement collapses to one or the other
        - Probabilities: P(0) = |α|², P(1) = |β|²
    
    Key Insight:
        - Not that we don't know the answer (epistemic)
        - Qubit genuinely exists in both states (ontic)
        - Measurement forces choice (wave function collapse)

Superposition Creation:
    
    Hadamard Gate (H):
        H|0⟩ = (|0⟩ + |1⟩)/√2
        Result: 50% |0⟩, 50% |1⟩ (equal superposition)
    
    General Ry Rotation:
        Ry(θ)|0⟩ = cos(θ/2)|0⟩ + sin(θ/2)|1⟩
        Result: P(0) = cos²(θ/2), P(1) = sin²(θ/2)
    
    Amplitude Analysis:
        - Amplitudes are complex numbers
        - Probability = |amplitude|² (squared magnitude)
        - Phase information: arg(amplitude)
        - Normalization: α² + β² = 1

Example 7A: Single-Qubit Superposition
    
    Circuit:
        |0⟩ →[H]→ (|0⟩+|1⟩)/√2 →[Measure]→ 50% each
    
    Expected Distribution (2048 shots):
        |0⟩: ~1024 counts (50%)
        |1⟩: ~1024 counts (50%)
    
    Theory vs Practice:
        Theory: exactly 50%-50%
        Practice: ~50% each (statistical noise)
        More shots → tighter convergence
    
    Key Point:
        Before measurement: genuine superposition
        After measurement: random classical bit
        Cannot predict individual shot
        But ensemble statistics are predictable

Example 7B: 2-Qubit Uniform Superposition
    
    Circuit:
        |00⟩ →[H on q0]→ (|00⟩+|10⟩)/√2 →[H on q1]→ (|00⟩+|01⟩+|10⟩+|11⟩)/2
    
    State Formula:
        |Psi⟩ = (|00⟩ + |01⟩ + |10⟩ + |11⟩)/2
    
    Probability Distribution:
        Equal probability for all 4 basis states
        Each state: 1/4 = 25%
        Expected (4096 shots): ~1024 each
    
    Visualization:
        |00⟩: 1024 ████████
        |01⟩: 1024 ████████
        |10⟩: 1024 ████████
        |11⟩: 1024 ████████
    
    Key Point:
        n qubits → 2^n equally likely states
        Each state has probability 1/2^n
        All basis states appear

Example 7C: Superposition State Counts Scaling
    
    Exponential Growth:
        1 qubit:  2^1 = 2 unique states
        2 qubits: 2^2 = 4 unique states
        3 qubits: 2^3 = 8 unique states
        4 qubits: 2^4 = 16 unique states
    
    General Formula:
        n qubits in superposition: 2^n possible outcomes
    
    State Space Growth:
        5 qubits:  32 states
        10 qubits: 1,024 states
        20 qubits: ~1 million states
        30 qubits: ~1 billion states
    
    Quantum Advantage:
        - Classically: need 2^n numbers to describe
        - Exponential explosion with more qubits
        - Quantum: use n qubits (linear resources)
        - Foundation of quantum computing power
    
    This Is Why Quantum Computing is Powerful:
        - More qubits → exponentially larger state space
        - Can process all states simultaneously
        - Interference can amplify correct answers
        - Quantum algorithms exploit this parallelism

Example 7D: Non-Uniform Superposition with Ry Gate
    
    General Rotation:
        Ry(θ)|0⟩ = cos(θ/2)|0⟩ + sin(θ/2)|1⟩
    
    Probability Formula:
        P(|0⟩) = cos²(θ/2)
        P(|1⟩) = sin²(θ/2)
    
    Example: Ry(π/3) [60 degrees]
        θ = π/3 rad = 60°
        cos(π/6) = √3/2 ≈ 0.866
        sin(π/6) = 1/2 = 0.5
        
        P(|0⟩) = (0.866)² ≈ 0.75 (75%)
        P(|1⟩) = (0.5)² = 0.25 (25%)
    
    Angle-Probability Mapping:
        θ = 0:   P(0)=100%, P(1)=0%
        θ = π/2: P(0)=50%, P(1)=50%
        θ = π:   P(0)=0%, P(1)=100%
       
        Can control probabilities by angle!
    
    Key Point:
        Ry gate enables all superposition ratios
        Not just 50%-50%
        Parametric control of probabilities

Phase vs Probability:
    
    Probability:
        |amplitude|² = observable
        Determines measurement probabilities
        Measured by taking measurements
    
    Phase:
        arg(amplitude) = phase
        Not directly observable
        But affects interference patterns
        Crucial for quantum algorithms
    
    Example:
        State 1: (|0⟩ + |1⟩)/√2
        State 2: (|0⟩ - |1⟩)/√2
        
        Same probabilities: 50% each
        Different phases: + vs -
        Measurement gives same results
        But they behave differently with more gates!

Interference:
    
    Constructive Interference:
        Amplitudes in same direction (same phase)
        Probabilities add up
        Outcome more likely
    
    Destructive Interference:
        Amplitudes in opposite directions (opposite phase)
        Probabilities cancel
        Outcome less likely or impossible
    
    Quantum Algorithm Strategy:
        Wrong answers: destructive interference
        Right answers: constructive interference
        Measurement likely gets right answer

Decoherence and Superposition
    
    Superposition Fragility:
        - Very sensitive to environment
        - Interaction with environment → measurement
        - Superposition lost (decoherence)
        - Why quantum computers need isolation
    
    Decoherence Time (T2):
        - Superposition lasts microseconds to milliseconds
        - Varies by qubit type
        - Temperature-dependent
        - Major engineering challenge
    
    Impact on Quantum Algorithms:
        - Must run fast (before decoherence)
        - Deeper circuits more susceptible
        - Error correction becomes necessary

Superposition vs Entanglement:
    
    Superposition (single qubit):
        - Qubit in multiple states
        - |0⟩ and |1⟩ simultaneously
        - Probabilities sum to 1
    
    Entanglement (multiple qubits):
        - Qubits correlated
        - State cannot factor
        - Measuring one affects others
        - Stronger quantum resource
    
    Both are essential for quantum computing!

Practical Superposition Applications:
    
    1. Quantum Search (Grover's Algorithm):
       - Create superposition of all states
       - Amplitude amplification
       - Measure to get answer
    
    2. Quantum Simulation:
       - Superposition of many molecular states
       - Compute many possibilities in parallel
       - Extract answer from interference
    
    3. Quantum Optimization:
       - Superposition of solution candidates
       - Quantum annealing toward optimum
       - Measurement gives best found

Requirements:
    - pip install qiskit qiskit-aer matplotlib

Usage:
    python Qiskit17_Superposition.py

Output:
    - Single-qubit superposition statistics (7A)
    - 2-qubit uniform superposition histogram (7B)
    - N-qubit scaling analysis (7C)
    - Non-uniform superposition with Ry gate (7D)

Key Takeaways:
    - Superposition: qubit is multiple states simultaneously
    - Enables exponential state space: 2^n for n qubits
    - Foundation of quantum computing advantage
    - Interference: phase differences affect probabilities
    - Decoherence limits superposition lifetime
    - Essential for all quantum algorithms
"""

from qiskit import QuantumCircuit  # Import QuantumCircuit class for building quantum circuits
from qiskit_aer import AerSimulator  # Import AerSimulator for classically simulating quantum circuits
from qiskit.visualization import plot_histogram  # Import histogram visualization (for potential use)
import matplotlib.pyplot as plt  # Import matplotlib for displaying plots
 
# ════════════════════════════════════════════════════════════════════════════
# Create simulator instance
# - AerSimulator: classical simulator for quantum circuits
# - Will execute all quantum circuits and return measurement counts
# - Can run with specified number of shots (repetitions)
# ════════════════════════════════════════════════════════════════════════════
sim = AerSimulator()
 
# ── 7A: Single-qubit superposition ───────────────────────────────────────
# PURPOSE:
#   Demonstrate single-qubit superposition with Hadamard gate
#   Create equal superposition: (|0⟩ + |1⟩)/√2
#   Verify 50%-50% probability distribution
# ─────────────────────────────────────────────────────────────────────────
qc1 = QuantumCircuit(1, 1)  # Create circuit with 1 quantum bit, 1 classical bit
qc1.h(0)  # Apply Hadamard gate to qubit 0
          # - Hadamard: √(2/2) * [1  1  ]  creates equal superposition
          #                       [1 -1]
          # - Maps |0⟩ to (|0⟩ + |1⟩)/√2 = 50% |0⟩ + 50% |1⟩
          # - Qubit is NOW in BOTH states simultaneously
qc1.measure(0, 0)  # Measure qubit 0, store result in classical bit 0
                   # - Measurement collapses superposition
                   # - Forces qubit to choose: either |0⟩ or |1⟩
                   # - Each measurement gives random result (50%-50% over many shots)
 
counts1 = sim.run(qc1, shots=2048).result().get_counts()  # Execute circuit 2048 times (shots)
                                                          # - Count how many times measured as '0' vs '1'
                                                          # - 2048 shots for statistical accuracy
                                                          # - Greater sample size → better estimates
print("=== 7A: 1-Qubit Superposition (2048 shots) ===")
print(f"  |0⟩ probability ≈ {counts1.get('0',0)/2048:.3f}")  # Get '0' count, divide by total shots to get probability
                                                             # - counts1.get('0',0): dictionary lookup, default 0 if missing
                                                             # - /2048: convert count to probability (0.0 to 1.0 scale)
                                                             # - {:.3f}: format to 3 decimal places
                                                             # - Expected: ≈ 0.500 (50%)
print(f"  |1⟩ probability ≈ {counts1.get('1',0)/2048:.3f}")  # Same calculation for |1⟩ state
                                                             # - Expected: ≈ 0.500 (50%)
                                                             # - Combined: 100% (probabilities must sum to 1)
 
# ── 7B: 2-Qubit uniform superposition ────────────────────────────────────
# PURPOSE:
#   Demonstrate 2-qubit superposition with all 4 basis states equally likely
#   Create state: (|00⟩ + |01⟩ + |10⟩ + |11⟩)/2 = each state 25%
#   Show visualization as histogram
# ─────────────────────────────────────────────────────────────────────────
qc2 = QuantumCircuit(2, 2)  # Create circuit with 2 quantum bits, 2 classical bits
qc2.h(0)  # Apply Hadamard to qubit 0
          # - Places qubit 0 in superposition: (|0⟩ + |1⟩)/√2
          # - Creates entanglement state after second H gate
qc2.h(1)  # Apply Hadamard to qubit 1
          # - Places qubit 1 in superposition: (|0⟩ + |1⟩)/√2
          # - After both H gates: (|00⟩ + |01⟩ + |10⟩ + |11⟩)/2
          # - All 4 two-bit basis states: |00⟩, |01⟩, |10⟩, |11⟩
          # - Each with probability 1/4 = 25%
qc2.measure([0, 1], [0, 1])  # Measure both qubits into both classical bits
                             # - Measures qubit 0 → classical bit 0
                             # - Measures qubit 1 → classical bit 1
                             # - Result: 2-bit string like "00", "01", "10", or "11"
 
counts2 = sim.run(qc2, shots=4096).result().get_counts()  # Run 4096 times
                                                          # - Larger sample size (4096 vs 2048)
                                                          # - More accurate statistics for 4 outcomes
                                                          # - Each outcome should appear ≈1024 times (4096/4)
print("\n=== 7B: 2-Qubit Uniform Superposition (4096 shots) ===")
for state, count in sorted(counts2.items()):  # Loop through each basis state and its count
                                              # - sorted(): alphabetically order states (00, 01, 10, 11)
                                              # - state: the bit string (e.g., "00")
                                              # - count: number of times measured (e.g., 1024)
    prob = count / 4096  # Convert count to probability
                         # - Divide by total shots to get normalized probability (0.0-1.0)
                         # - Expected: ≈0.25 (25%) for each state in superposition
    bar  = '█' * int(prob * 40)  # Create text-based bar chart
                                 # - Multiply probability by 40 for bar length (0-40 blocks)
                                 # - int(): truncate to integer number of blocks
                                 # - '█': Unicode block character for visualization
    print(f"  |{state}⟩: {count:5d} shots  ({prob:.3f})  {bar}")  # Print formatted output
                                                                  # - {count:5d}: right-align count in 5-character field
                                                                  # - {prob:.3f}: format probability to 3 decimals
                                                                  # - bar: the text-based histogram
 
# ── 7C: N-qubit superposition — exponential state space ───────────────────
# PURPOSE:
#   Demonstrate exponential growth of superposition states: 2^n for n qubits
#   Show scaling: 1Q→2, 2Q→4, 3Q→8, 4Q→16 states
#   Illustrate quantum computational advantage
# ─────────────────────────────────────────────────────────────────────────
print("\n=== 7C: Superposition State Counts by Qubit Count ===")
for n in range(1, 5):  # Loop n from 1 to 4 (1, 2, 3, 4 qubits)
                        # - range(1, 5) excludes 5 (stops at 4)
                        # - Examine state space growth: 2¹, 2², 2³, 2⁴
    qcN = QuantumCircuit(n, n)  # Create circuit with n qubits and n classical bits
    for i in range(n):  # Loop through each qubit index (0 to n-1)
        qcN.h(i)  # Apply Hadamard to qubit i
                  # - Each Hadamard doubles the number of states in superposition
                  # - After i Hadamards: 2^i states
                  # - After n Hadamards: 2^n states (all basis states equally likely)
    qcN.measure(range(n), range(n))  # Measure all n qubits
                                     # - Measure qubits 0 to n-1
                                     # - Store in classical bits 0 to n-1
                                     # - Results collapse superposition to single n-bit string
    counts_n = sim.run(qcN, shots=8192).result().get_counts()  # Run with large sample (8192 shots)
                                                               # - Sufficient to observe all 2^n states
    unique_states = len(counts_n)  # Count unique measurement outcomes
                                   # - Should be ≈2^n states
                                   # - May have 0-50% missing due to finite sampling
    expected = 2**n  # Mathematical expectation: 2^n states
                     # - 1 qubit: 2¹ = 2 states
                     # - 2 qubits: 2² = 4 states
                     # - 3 qubits: 2³ = 8 states
                     # - 4 qubits: 2⁴ = 16 states
    print(f"  {n} qubit(s): {unique_states} unique states observed "
          f"(expected={expected})")  # Print results
                                     # - Shows exponential state space growth
                                     # - Demonstrates quantum advantage: n qubits → 2^n states
                                     # - Classical: would need 2^n separate numbers
 
# ── 7D: Non-uniform superposition with rotation gate Ry ───────────────────
# PURPOSE:
#   Demonstrate controllable superposition with Ry (Y-rotation) gate
#   Create arbitrary probabilities: P(0) = cos²(θ/2), P(1) = sin²(θ/2)
#   Show angle-probability relationship
# ─────────────────────────────────────────────────────────────────────────
import math  # Import mathematics module for cos() and sin() functions
theta = math.pi / 3  # Set rotation angle θ = π/3 radians = 60 degrees
                     # - Full rotation: 2π radians = 360°
                     # - π/3 radians: 1/6 of full rotation
                     # - 60° rotation will give specific probabilities
qc4 = QuantumCircuit(1, 1)  # Create 1-qubit circuit
qc4.ry(theta, 0)  # Apply Ry(θ) rotation to qubit 0
                  # - Ry gate: rotation around Y-axis in Bloch sphere
                  # - Formula: Ry(θ)|0⟩ = cos(θ/2)|0⟩ + sin(θ/2)|1⟩
                  # - Probability P(|0⟩) = cos²(θ/2)
                  # - Probability P(|1⟩) = sin²(θ/2)
                  # - Can create ANY superposition ratio by choosing θ
                  # - θ=0: |0⟩ (all 0s), θ=π: |1⟩ (all 1s), θ=π/2: equal (50%-50%)
qc4.measure(0, 0)  # Measure qubit 0
                   # - Collapses to either |0⟩ or |1⟩
                   # - Probability depends on θ
 
counts4 = sim.run(qc4, shots=4096).result().get_counts()  # Run 4096 times for statistics
p0 = counts4.get('0', 0) / 4096  # Calculate measured probability of |0⟩
                                 # - Divide observed count by total shots
                                 # - Convert to probability (0.0-1.0)
p1 = counts4.get('1', 0) / 4096  # Calculate measured probability of |1⟩
                                 # - Should equal 1.0 - p0 (probabilities sum to 1)
print(f"\n=== 7D: Non-Uniform Superposition Ry(π/3) ===")
print(f"  P(|0⟩) measured ≈ {p0:.3f}  (theory: {math.cos(theta/2)**2:.3f})")  # Print |0⟩ probability comparison
                                                                             # - Measured: observed from experiments
                                                                             # - Theory: calculated from formula cos²(θ/2)
                                                                             # - theta/2 = π/6 radians = 30°
                                                                             # - cos(π/6) ≈ 0.866
                                                                             # - cos²(π/6) ≈ 0.75 (expected 75%)
print(f"  P(|1⟩) measured ≈ {p1:.3f}  (theory: {math.sin(theta/2)**2:.3f})")  # Print |1⟩ probability comparison
                                                                             # - Measured: observed from experiments
                                                                             # - Theory: calculated from formula sin²(θ/2)
                                                                             # - sin(π/6) = 0.5
                                                                             # - sin²(π/6) = 0.25 (expected 25%)
                                                                             # - Measured should match theory within statistical noise