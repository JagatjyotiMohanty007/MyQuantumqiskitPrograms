"""Qiskit File 15: Simulating with AerSimulator - Methods and Statevector

Module: aer_simulator
Description:
    This module explores the Aer quantum simulator, the primary tool for testing
    and developing quantum circuits without hardware. Shows different simulation methods.

What Is Aer?
    
    Aer = Accelerated Emulation Resource
    - Qiskit's high-performance local quantum simulator
    - Part of qiskit-aer package
    - Written in C++ for performance
    - Multiple simulation methods for different needs
    - Simulates quantum circuits up to ~30 qubits (classical resources permitting)

Simulation Methods:

1. Shot-Based Simulation (Default) (5A)
    
    What It Does:
        - Runs circuit many times (shots)
        - Each run produces measurement outcome
        - Returns histogram of outcomes
    
    Usage:
        sim = AerSimulator()  # Default simulator
        counts = sim.run(qc, shots=1024).result().get_counts()
    
    Output:
        {'00': 512, '11': 512}  # Dictionary of outcome: count
    
    Advantages:
        - Realistic (actual quantum computers measure multiple times)
        - Efficient simulation
        - Fast computation
        - Statistical ensemble approach
    
    Disadvantages:
        - Cannot see exact state amplitudes
        - Need many shots for accurate statistics
        - Measurement noise not included (ideal simulation)
    
    Use Cases:
        - Algorithm development
        - Testing circuits
        - Performance analysis
        - Circuit optimization
    
    Shot Count Considerations:
        100   shots  : Quick test, low precision
        512   shots  : Standard development
        1024  shots  : Good statistics (±3%)
        2048  shots  : Better statistics (±2%)
        4096  shots  : For publication (±1.5%)
        8192+ shots  : Very precise results

2. Statevector Simulation (5B)
    
    What It Does:
        - Tracks full quantum state vector throughout circuit
        - Returns exact state amplitudes (complex numbers)
        - No measurement needed (gets statevector directly)
    
    Usage:
        sim_sv = AerSimulator(method='statevector')
        qc.save_statevector()  # Important: must save state
        sv = sim_sv.run(qc).result().get_statevector()
    
    Output:
        Complex array: [amplitude_00, amplitude_01, amplitude_10, amplitude_11]
        Example: [0.7071+0j, 0, 0, 0.7071+0j] for Bell state
    
    State Vector Properties:
        - Length 2^n for n qubits
        - Complex amplitudes (real + imaginary parts)
        - Normalization: sum(|amplitudes|²) = 1
        - Probability: P(outcome) = |amplitude|²
    
    Bell State Example:
        |Φ+⟩ = (|00⟩ + |11⟩)/√2
        State vector: [1/√2, 0, 0, 1/√2] ≈ [0.7071, 0, 0, 0.7071]
        Probabilities:
            P(|00⟩) = |0.7071|² = 0.5 (50%)
            P(|11⟩) = |0.7071|² = 0.5 (50%)
            P(|01⟩) = |0|² = 0
            P(|10⟩) = |0|² = 0
    
    Advantages:
        - Perfect knowledge of state
        - No statistical noise
        - Exact probabilities
        - Phase information available
        - Debugging quantum states
    
    Disadvantages:
        - Exponential memory: 2^n complex numbers
        - Not realistic (quantum computer doesn't store state vector)
        - Limited to ~25-30 qubits practically
        - No shot sampling (runs once per circuit)
        - Phase information often inaccessible physically
    
    Use Cases:
        - Algorithm verification
        - Educational understanding
        - Debugging circuits
        - Phase analysis
        - Small-scale simulations
        - Theoretical calculations
    
    Important: save_statevector()
        qc.save_statevector()  # Essential!
        Without this, cannot retrieve state vector
        Instruction adds to circuit end

3. Unitary Simulation
    
    Alternative method='unitary'
    Returns circuit as unitary matrix (not shown in this file)
    Useful for circuit analysis but rarely used in practice

Basis State Ordering:
    
    Qiskit Convention (Big-Endian):
        |q_0 q_1 q_2 ... q_n⟩
        
        2-qubit example:
            Index 0: |00⟩ (both qubits = 0)
            Index 1: |01⟩ (q0=1, q1=0)
            Index 2: |10⟩ (q0=0, q1=1)  # Note: reversed from left!
            Index 3: |11⟩ (both = 1)
    
    Bit String Ordering:
        '00': leftmost bit = qubit 0
        '11': rightmost bit = qubit n-1

Entanglement Example (Bell State):
    
    Circuit:
        qc.h(0)       # Hadamard on qubit 0
        qc.cx(0, 1)   # CNOT: q0 control, q1 target
    
    State Evolution:
        |00⟩ →[H] → (|00⟩ + |10⟩)/√2 →[CX] → (|00⟩ + |11⟩)/√2
    
    Final State Vector:
        [1/√2, 0, 0, 1/√2] ≈ [0.7071, 0, 0, 0.7071]
    
    Probabilities:
        00: 50%, 11: 50%, others: 0%
    
    Key Insight:
        Only |00⟩ and |11⟩ possible
        Qubits perfectly correlated (entangled)
        Cannot factor state into independent qubits

Result Object Properties:
    
    result.backend_name
        String name of simulator: 'aer_simulator'
    
    result.job_id
        Unique identifier for this simulation run
    
    result.success
        Boolean: True if simulation completed without errors
    
    result.time_taken
        Seconds elapsed for simulation
    
    result.metadata
        Additional information about run

Shot Sampling (Important Detail):
    
    Phase 1: Simulate Circuit
        - Start from |00...0⟩
        - Apply each gate
        - Reach final state
    
    Phase 2: Generate Shots
        - Sample from state distribution
        - Each sample = one measurement outcome
        - Repeat 'shots' times
    
    This is why results vary with shots:
        result1 = sim.run(qc, shots=100)  # Might get {'00': 48, '11': 52}
        result2 = sim.run(qc, shots=100)  # Might get {'00': 51, '11': 49}
        Both correct, just statistical variation

Memory Usage:
    
    n qubits = 2^n complex numbers
    Each complex = 16 bytes (2 x 8-byte floats)
    
    n=10: 2^10 = 1K states × 16 = 16 KB (trivial)
    n=20: 2^20 = 1M states × 16 = 16 MB (fine)
    n=25: 2^25 = 32M states × 16 = 512 MB (okay)
    n=30: 2^30 = 1B states × 16 = 16 GB (needs good computer)
    n=35: Would need 512 GB (impractical)

Comparison Table:
    
    Feature              | Shot-Based    | Statevector
    ---------------------|---------------|---------------------
    Simulation           | Ensemble      | Exact trajectory
    Output               | Counts        | Amplitudes
    Realism              | High          | Low
    Noise included       | Optional      | No
    Memory               | O(n)          | O(2^n)
    Speed                | Fast          | Slower
    Max qubits           | Larger        | ~25-30
    Debugging            | Harder        | Easier
    Phase info           | Lost          | Exact
    Use case             | Practical     | Theoretical

Best Practices:
    
    1. Start with statevector for small circuits (~5 qubits)
       - Understand exactly what's happening
       - Debug phase issues
       - Verify algorithm correctness
    
    2. Switch to shot-based for medium circuits
       - More realistic
       - Handles noise models
       - Performance testing
    
    3. Always check results make sense
       - Verify probabilities sum to 1
       - Check for expected entanglement
       - Sanity check against theory

Requirements:
    - pip install qiskit qiskit-aer

Usage:
    python Qiskit15_Aer_Simulator.py

Key Takeaways:
    - Aer is primary tool for quantum circuit development
    - Shot-based = practical, statevector = theoretical
    - Each method has trade-offs
    - Choose based on your needs
    - Simulation crucial before real hardware
"""

from qiskit import QuantumCircuit  # Circuit class
from qiskit_aer import AerSimulator  # Aer simulator
import numpy as np  # Numerical operations
 
# ══ 5A: Default simulation (shot-based) ════════════════════════════════╗
# Create default AerSimulator (uses shot-based simulation)
sim = AerSimulator()
 
# Create circuit: 2 qubits, 2 classical bits
qc = QuantumCircuit(2, 2)
# Apply Hadamard to qubit 0 (create superposition)
qc.h(0)
# Apply CNOT: qubit 0 is control, qubit 1 is target
# Creates Bell state: (|00⟩ + |11⟩)/√2
qc.cx(0, 1)
# Measure both qubits
qc.measure([0, 1], [0, 1])
 
print("=== 5A: Default Shot-Based Simulation ===")
print(qc.draw(output='text'))
 
# Run with different shot counts to show statistics convergence
# Fewer shots: more statistical noise
# More shots: better statistics
for shots in [100, 500, 1000, 5000]:
    # Run circuit with specified number of shots
    counts = sim.run(qc, shots=shots).result().get_counts()
    # Calculate total number of shots (sum of counts)
    total = sum(counts.values())
    # Calculate percentage for |00⟩ state
    p00 = counts.get('00', 0) / total * 100
    # Calculate percentage for |11⟩ state (should be ~50% each)
    p11 = counts.get('11', 0) / total * 100
    # Print formatted results
    print(f"shots={shots:5d}  |00⟩={p00:.1f}%  |11⟩={p11:.1f}%")
 
# ══ 5B: Statevector simulation (exact amplitudes) ═══════════════════════
# Create simulator with statevector method (exact simulation)
# Instead of sampling, returns exact state vector
sim_sv = AerSimulator(method='statevector')
 
# Create circuit (no classical bits needed for statevector method)
# We don't measure - instead save the state vector
qc_sv = QuantumCircuit(2)
# Apply Hadamard to qubit 0
qc_sv.h(0)
# Apply CNOT to create Bell state
qc_sv.cx(0, 1)
# save_statevector() instruction tells simulator to return state vector
# Must be called to retrieve state vector
qc_sv.save_statevector()
 
# Run on statevector simulator
result_sv = sim_sv.run(qc_sv).result()
# Extract exact statevector (complex array)
statevector = result_sv.get_statevector()
 
print("\n=== 5B: Exact Statevector (Bell State |Φ+⟩) ===")
print("State vector amplitudes:")
# Basis state labels for 2-qubit system
basis = ['|00⟩', '|01⟩', '|10⟩', '|11⟩']
# Iterate through each basis state and its amplitude
for label, amp in zip(basis, statevector):
    # Probability is squared magnitude of amplitude
    prob = abs(amp)**2
    # Print amplitude and probability  
    print(f"  {label}: amplitude={amp:.4f}  probability={prob:.4f}")
 
# ══ 5C: Accessing result metadata ═════════════════════════════════════════
# Run on default simulator with 1024 shots
result = sim.run(qc, shots=1024).result()
print("\n=== 5C: Result Metadata ===")
# Get backend name (which simulator was used)
print(f"  Backend name : {result.backend_name}")
# Get unique job identifier for this execution
print(f"  Job ID       : {result.job_id}")
# Check if execution was successful
print(f"  Success      : {result.success}")
# Get execution time in seconds
print(f"  Time taken   : {result.time_taken:.4f} seconds")
