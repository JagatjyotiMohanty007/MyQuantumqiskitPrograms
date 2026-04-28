"""Qiskit File 18: Multi-Qubit Gates - CX, CCX (Toffoli), SWAP, CZ

Module: multi_qubit_gates
Description:
    This module explores quantum gates that operate on multiple qubits.
    These gates create interactions and entanglement between qubits.

Why Multi-Qubit Gates?
    
    Single-Qubit Gates:
        - Act independently on each qubit
        - No interaction between qubits
        - Can be parallelized
        - Limited power
    
    Multi-Qubit Gates:
        - Couple qubits together
        - Create entanglement
        - Enable quantum computing power
        - Require careful timing
    
    Key Insight:
        Single-qubit + multi-qubit gates → universal computation

The Four Essential Multi-Qubit Gates:

1. CNOT Gate (CX - Controlled-NOT)
    
    Structure:
        CNOT(control, target)
        - If control qubit = |1⟩, flip target qubit
        - If control qubit = |0⟩, do nothing
    
    Truth Table:
        Control | Target | Output
        --------|--------|-------
          |0⟩    |  |0⟩   |  |0⟩
          |0⟩    |  |1⟩   |  |1⟩
          |1⟩    |  |0⟩   |  |1⟩
          |1⟩    |  |1⟩   |  |0⟩
    
    In Superposition:
        Interesting behavior when control is superposition
        Creates entanglement
    
    Quantum Circuit Example:
        qc.h(0)              # Superposition on control
        qc.cx(0, 1)          # CNOT
        Result: Entangled state (|00⟩ + |11⟩)/√2
    
    Key Properties:
        - CNOT ⁄ 1 = identity (self-inverse)
        - Reversible (can undo)
        - Entangles qubits
        - Essential for most algorithms
    
    Use Cases:
        - All quantum algorithms
        - Creating Bell states
        - Quantum teleportation
        - Quantum error correction
        - Most common multi-qubit gate

2. Toffoli Gate (CCX - Controlled-Controlled-NOT)
    
    Structure:
        CCX(control1, control2, target)
        - If control1 = |1⟩ AND control2 = |1⟩
        - Then flip target
        - Otherwise do nothing
    
    Function: Quantum AND gate
    
    Truth Table:
        C1  | C2  | T  || Output
        ----|-----|----||-------
        |0⟩| |0⟩| |0⟩ ||  |0⟩
        |0⟩| |0⟩| |1⟩ ||  |1⟩
        |0⟩| |1⟩| |0⟩ ||  |0⟩
        |0⟩| |1⟩| |1⟩ ||  |1⟩
        |1⟩| |0⟩| |0⟩ ||  |0⟩
        |1⟩| |0⟩| |1⟩ ||  |1⟩
        |1⟩| |1⟩| |0⟩ ||  |1⟩  <- Only case where T flips
        |1⟩| |1⟩| |1⟩ ||  |0⟩
    
    Key Properties:
        - Classical universal gate (can build any AND/OR)
        - Reversible
        - Requires both controls to be |1⟩
        - More expensive than CNOT (3 qubits)
    
    Use Cases:
        - Quantum algorithms with conditionals
        - Arithmetic circuits
        - Control complexity
        - Multiple conditions

3. SWAP Gate
    
    Structure:
        SWAP(qubit0, qubit1)
        - Exchange states of two qubits
        - qubit0 → receives qubit1's state
        - qubit1 → receives qubit0's state
    
    Example:
        Before: q0=|1⟩, q1=|0⟩
        SWAP(q0, q1)
        After:  q0=|0⟩, q1=|1⟩
    
    Implementation:
        SWAP(q0, q1) = CX(q0, q1) + CX(q1, q0) + CX(q0, q1)
        Uses 3 CNOT gates
    
    Key Properties:
        - SWAP ⁄ SWAP = identity
        - Entangles qubits temporarily
        - Often used for routing on hardware
        - Expensive (3 CNOTs)
    
    Use Cases:
        - Physical qubit routing
        - Layout optimization
        - Hardware mapping
        - Reordering qubits

4. CZ Gate (Controlled-Z)
    
    Structure:
        CZ(control, target)
        - If both qubits are |1⟩
        - Apply Z gate (phase flip) to |1⟩ state
        - Otherwise do nothing
    
    Effect:
        Places phase shift on |11⟩ state
        |11⟩ changes phase by π
    
    Interaction with Superposition:
        When both qubits in superposition, creates entanglement
        Phase difference affects interference
    
    Key Properties:
        - Symmetric (can reverse control/target)
        - Phase-sensitive entanglement
        - Diagonal in computational basis
        - CZ ⁄ CZ = identity
    
    Use Cases:
        - Phase feedback
        - Adiabatic quantum computing
        - Graph problems
        - Alternative to CNOT for some algorithms

Comparison Table:
    
    Gate | # Qubits | Function      | Reversible | Common | Complexity
    -----|----------|---------------|------------|--------|----------
    CNOT | 2        | Bit flip if C  | Yes        | Very   | 1 CNOT
    CCX  | 3        | AND gate      | Yes        | Rare   | 3 CNOT
    SWAP | 2        | Exchange      | Yes        | Often  | 3 CNOT
    CZ   | 2        | Phase if C,T  | Yes        | Rare   | 1 CZ / 1 CNOT

Entanglement Creation:
    
    How Multi-Qubit Gates Create Entanglement:
        1. Single qubits: independent
        2. Apply CNOT with H-gate control
        3. Result: qubits correlated
        4. State cannot factor into single-qubit states
    
    Bell State Creation:
        qc.h(0)      # Create superposition
        qc.cx(0, 1)  # Entangle
        Result: (|00⟩ + |11⟩)/√2  # Bell state

Physical Implementation:
    
    Why Hard to Implement?
        - Requires precise timing
        - Requires strong qubit-qubit coupling
        - Errors very likely (error rates ~0.1-1%)
        - Different for each qubit technology
    
    Native Gates (vary by hardware):
        - Trapped ions: very good CNOT (~99.9%)
        - Superconducting: good CNOT (~99%)
        - Photonic: difficult CNOT (~90%)
    
    Gate Overhead:
        CNOT error rate: ~10^-3 (0.1%)
        With 1000 gates in circuit: ~30% error
        Error correction: add even more gates!

Gate Compilation:
    
    Circuit Optimization:
        - Not all gates are native
        - Compiler converts to hardware gates
        - CZ can be implemented using CNOT
        - SWAP = 3x CNOT
    
    Optimization Goal:
        - Minimize gate count (reduce errors)
        - Minimize depth (faster execution)
        - Map to hardware topology (avoid routing overhead)
    
    Transpilation:
        from qiskit import transpile
        compiled = transpile(qc, backend=simulator)
        # Optimizes circuit for specific backend

Quantum Gate Universality:
    
    Universal Gate Set:
        Any single-qubit gate + CNOT = can build any quantum circuit
    
    Alternative Universal Sets:
        - {H, S, T, CNOT}
        - {Rz, Rx, CNOT}
        - {CZ, single-qubit}
    
    Why Universal?
        - Single-qubit gates: arbitrary single-qubit rotations
        - Multi-qubit gate: create entanglement
        - Combination: any unitary operation

Requirements:
    - pip install qiskit qiskit-aer

Usage:
    python Qiskit18_Multi_Qubit_Gates.py

Output:
    - CNOT truth table (8A)
    - Toffoli truth table (8B)
    - SWAP gate demonstration (8C)
    - CZ gate result (8D)

Key Takeaways:
    - Multi-qubit gates essential for quantum computing
    - CNOT most important (used in almost all algorithms)
    - Toffoli enables classical-like conditionals
    - SWAP used for physical routing
    - CZ offers phase-based entanglement
    - Gate implementation varies by hardware
    - Error rates limit circuit depth
"""

from qiskit import QuantumCircuit  # Import QuantumCircuit for building quantum circuits
from qiskit_aer import AerSimulator  # Import classical simulator for quantum computation
 
# ════════════════════════════════════════════════════════════════════════════
# Initialize simulator
# - AerSimulator: uses classical methods to simulate quantum circuits
# - Used for all demonstrations in this file
# ════════════════════════════════════════════════════════════════════════════
sim = AerSimulator()
 
# ── 8A: CNOT / CX Gate truth table ───────────────────────────────────────
# PURPOSE:
#   Demonstrate CNOT gate with all 4 input combinations (00, 01, 10, 11)
#   Verify truth table: target flipped only if control is |1⟩
# ─────────────────────────────────────────────────────────────────────────
print("=== 8A: CNOT Gate Truth Table ===")
print("Control | Target | Output")
print("--------+--------+-------")
for ctrl, tgt in [(0,0),(0,1),(1,0),(1,1)]:  # Loop through all 4 basis states
                                             # - (0,0): control=|0⟩, target=|0⟩
                                             # - (0,1): control=|0⟩, target=|1⟩
                                             # - (1,0): control=|1⟩, target=|0⟩
                                             # - (1,1): control=|1⟩, target=|1⟩
    qc = QuantumCircuit(2, 2)  # Create 2-qubit, 2-classical-bit circuit
    if ctrl: qc.x(0)  # If control should be |1⟩, apply X gate (NOT) to qubit 0
                      # - X gate: |0⟩ → |1⟩ (bit flip)
                      # - This prepares control=|1⟩ state
    if tgt:  qc.x(1)  # If target should be |1⟩, apply X gate to qubit 1
                      # - Same purpose: prepare target=|1⟩
    qc.cx(0, 1)  # Apply CNOT (CX) gate: control=qubit 0, target=qubit 1
                 # - CX truth table:
                 #   Control|Target → Control|Target⊕Control
                 #     0    |  0    →    0    |    0
                 #     0    |  1    →    0    |    1
                 #     1    |  0    →    1    |    1  (target flipped!)
                 #     1    |  1    →    1    |    0  (target flipped!)
    qc.measure([0, 1], [0, 1])  # Measure both qubits into classical bits
                                # - Qubit 0 → classical bit 0
                                # - Qubit 1 → classical bit 1
    counts = sim.run(qc, shots=1).result().get_counts()  # Run once (deterministic, no randomness)
                                                         # - get_counts(): returns {'bitstring': count}
    result_str = list(counts.keys())[0]  # Extract bit string from counts dictionary
                                         # - counts.keys(): dictionary keys (bit strings)
                                         # - list(...)[0]: get first (only) key
                                         # - result_str: e.g., '10' (qubit 1, qubit 0)
    print(f"  {ctrl}       |   {tgt}    |  {result_str}  (c={result_str[1]}, t={result_str[0]})")  # Format output
                                                                                                # - result_str[1]: control bit (qubit 0)
                                                                                                # - result_str[0]: target bit (qubit 1)
                                                                                                # - Verify: if ctrl=1, target should flip
 
# ── 8B: Toffoli (CCX) Gate – quantum AND ──────────────────────────────────
# PURPOSE:
#   Demonstrate Toffoli (Controlled-Controlled-NOT) gate
#   Target flips only if BOTH controls are |1⟩ (logical AND operation)
# ─────────────────────────────────────────────────────────────────────────
print("\n=== 8B: Toffoli (CCX) Gate ===")
print("Control0 | Control1 | Target | Output")
for c0, c1, tgt in [(0,0,0),(0,1,0),(1,0,0),(1,1,0)]:  # Loop through 4 representative cases
                                                       # - Fixing target=|0⟩ for simplicity
                                                       # - Varying both controls
    qc = QuantumCircuit(3, 3)  # Create 3-qubit, 3-classical-bit circuit
                               # - Qubit 0: control 0
                               # - Qubit 1: control 1
                               # - Qubit 2: target
    if c0:  qc.x(0)  # If control 0 should be |1⟩, apply X gate
                     # - Prepares control 0 = |1⟩
    if c1:  qc.x(1)  # If control 1 should be |1⟩, apply X gate
                     # - Prepares control 1 = |1⟩
    if tgt: qc.x(2)  # If target should start as |1⟩, apply X gate
                     # - Prepares target = |1⟩
    qc.ccx(0, 1, 2)  # Apply Toffoli (CCX) gate
                     # - ccx(control1, control2, target)
                     # - Toffoli flips target only if BOTH controls are |1⟩
                     # - Toffoli truth table (target column):
                     #   c0|c1 → target flips if c0=1 AND c1=1
                     #   0 |0  → no flip
                     #   0 |1  → no flip
                     #   1 |0  → no flip
                     #   1 |1  → FLIP (both controls are 1)
    qc.measure([0, 1, 2], [0, 1, 2])  # Measure all 3 qubits
    counts = sim.run(qc, shots=1).result().get_counts()  # Single shot (deterministic)
    r = list(counts.keys())[0]  # Extract result bit string
                                # - e.g., '011' means qubit 2 = '0', qubit 1 = '1', qubit 0 = '1'
    print(f"  {c0}        |    {c1}     |   {tgt}    |  {r}")  # Print result
                                                           # - Verify: flip only when c0=1 AND c1=1
 
# ── 8C: SWAP Gate ─────────────────────────────────────────────────────────
# PURPOSE:
#   Demonstrate SWAP gate: exchange values of two qubits
#   Useful for qubit routing on quantum hardware
# ─────────────────────────────────────────────────────────────────────────
print("\n=== 8C: SWAP Gate ===")
qc_swap = QuantumCircuit(2, 2)  # Create 2-qubit circuit
qc_swap.x(0)  # Apply NOT gate to qubit 0
              # - Prepares qubit 0 = |1⟩
              # - Qubit 1 remains = |0⟩
              # - Initial state: |10⟩ (qubit 1 then qubit 0)
qc_swap.swap(0, 1)  # Apply SWAP gate: exchange qubits 0 and 1
                    # - swap(qubit_a, qubit_b): exchange qubits
                    # - After SWAP: qubit 0 becomes |0⟩, qubit 1 becomes |1⟩
                    # - New state: |01⟩ (qubits swapped)
qc_swap.measure([0, 1], [0, 1])  # Measure both qubits
                                 # - Measure qubit 0 → classical bit 0
                                 # - Measure qubit 1 → classical bit 1
counts_swap = sim.run(qc_swap, shots=100).result().get_counts()  # Run 100 times (should all give same result)
                                                                  # - Since no superposition, deterministic
print(f"  Before SWAP: q0=|1⟩, q1=|0⟩")  # Document initial state
print(f"  After SWAP:  counts={counts_swap}")  # Print result
                                              # - Should show '01' for majority/all shots
                                              # - Qubit 1 now |1⟩, qubit 0 now |0⟩
 
# ── 8D: CZ Gate – phase-sensitive entanglement ────────────────────────────
# PURPOSE:
#   Demonstrate CZ (Controlled-Z) gate: applies phase flip to |11⟩ component
#   Creates phase-based entanglement (different from CNOT correlation)
# ─────────────────────────────────────────────────────────────────────────
print("\n=== 8D: CZ Gate (Controlled-Z) ===")
qc_cz = QuantumCircuit(2, 2)  # Create 2-qubit circuit
qc_cz.h(0)  # Apply Hadamard to qubit 0
            # - H: |0⟩ → (|0⟩ + |1⟩)/√2
            # - Qubit 0 in superposition
qc_cz.h(1)  # Apply Hadamard to qubit 1
            # - Qubit 1 in superposition
            # - Combined state: (|00⟩ + |01⟩ + |10⟩ + |11⟩)/2
qc_cz.cz(0, 1)  # Apply CZ gate: controlled-Z
                # - CZ: applies Z gate (phase flip) to target if control is |1⟩
                # - Z gate: |0⟩ → |0⟩, |1⟩ → -|1⟩ (phase flip)
                # - Effect: flips phase of |11⟩ component only
                # - After CZ: (|00⟩ + |01⟩ + |10⟩ - |11⟩)/2
qc_cz.h(0)  # Apply Hadamard to qubit 0 AGAIN (inverse of first H)
            # - Maps superposition basis to σ_x basis
            # - Prepares for phase-to-amplitude conversion
qc_cz.h(1)  # Apply Hadamard to qubit 1 AGAIN
            # - Now |11⟩ becomes |00⟩ with different probability
            # - CZ phase effect now affects measurement probabilities
            # - Due to phase difference in |11⟩ component, specific measurement pattern emerges
qc_cz.measure([0, 1], [0, 1])  # Measure both qubits
                               # - Collapse superposition with phase effects
                               # - Measurement outcome affected by CZ phase
counts_cz = sim.run(qc_cz, shots=1024).result().get_counts()  # Run 1024 times for statistics
                                                              # - With phase effects, not uniform distribution
print(f"  H-CZ-H result (should collapse to |11⟩): {counts_cz}")  # Print result
                                                                 # - Due to phase dynamics, certain outcomes favored
                                                                 # - This is quantum interference effect