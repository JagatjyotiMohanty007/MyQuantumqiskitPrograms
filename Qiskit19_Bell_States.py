"""Qiskit File 19: Entanglement - All Four Bell States

Module: bell_states_and_entanglement
Description:
    This module explores Bell states, the maximally entangled two-qubit states.
    Bell states are fundamental to quantum information and quantum algorithms.

What Is Entanglement?
    
    Separable State (Not Entangled):
        |State⟩ = |State_q0⟩ ⊗ |State_q1⟩
        Qubits independent
        Can describe each qubit separately
        Measurement of one doesn't affect other
    
    Entangled State:
        |State⟩ ≠ |State_q0⟩ ⊗ |State_q1⟩
        Qubits correlated
        Cannot describe individually
        Measurement of one affects other
        Non-local correlation
    
    Key Insight:
        Entanglement is the key resource for quantum computing
        More powerful than superposition alone
        Enables communication and computation

Bell States:
    
    Definition:
        Four maximally entangled two-qubit states
        Also called EPR pairs (Einstein-Podolsky-Rosen)
        Named after physicist John Bell
    
    Why "Maximally" Entangled?
        - Measurement of one qubit reveals other completely
        - Perfect correlation (or anti-correlation)
        - No mutual information remains
        - Strongest possible entanglement for 2 qubits

The Four Bell States:

1. |Phi+⟩ = (|00⟩ + |11⟩)/√2
    
    Creation Circuit:
        qc.h(0)       # Hadamard on qubit 0
        qc.cx(0, 1)   # CNOT with q0 control, q1 target
    
    State Evolution:
        |00⟩ →[H] → (|00⟩ + |10⟩)/√2 →[CX] → (|00⟩ + |11⟩)/√2
    
    Distinguishing Feature:
        - Qubits are always the same (both 0 or both 1)
        - Perfect positive correlation
        - When measure q0=0, then q1=0
        - When measure q0=1, then q1=1
    
    Measurement Outcomes:
        50% get |00⟩
        50% get |11⟩
        0% get |01⟩ or |10⟩
    
    Property:
        Even parity (both 0 or both 1)
        "+" indicates symmetric
    
    Use Cases:
        - Quantum teleportation (Alice → Bob)
        - Quantum cryptography
        - Quantum key distribution (QKD)
        - GHZ state building block

2. |Phi-⟩ = (|00⟩ - |11⟩)/√2
    
    Creation Circuit:
        qc.h(0)       # Hadamard on qubit 0
        qc.z(0)       # Z gate (phase flip) on qubit 0
        qc.cx(0, 1)   # CNOT
    
    State Evolution:
        |00⟩ →[H] → (|00⟩ + |10⟩)/√2 →[Z] → (|00⟩ - |10⟩)/√2 →[CX] → (|00⟩ - |11⟩)/√2
    
    Distinguishing Feature:
        - Qubits always the same (both 0 or both 1)
        - Same measurement outcomes as |Phi+⟩
        - BUT different phase! (minus sign = -1)
    
    Measurement Outcomes:
        50% get |00⟩
        50% get |11⟩
        All measurement identical to |Phi+⟩
    
    Key Insight:
        Phase information invisible to measurement
        Shows phase is important for quantum gates
        Two different states, same measurement clicks
    
    Property:
        Even parity
        "-" indicates opposite phase relative to |Phi+⟩
    
    Use Cases:
        - Quantum error correction (phase correction)
        - Interferometry
        - Phase measurement experiments

3. |Psi+⟩ = (|01⟩ + |10⟩)/√2
    
    Creation Circuit:
        qc.x(1)       # X gate (bit flip) on qubit 1
        qc.h(0)       # Hadamard on qubit 0
        qc.cx(0, 1)   # CNOT
    
    State Evolution:
        |00⟩ →[X] → |01⟩ →[H] → (|01⟩ + |11⟩)/√2 →[CX] → (|01⟩ + |10⟩)/√2
    
    Distinguishing Feature:
        - Qubits are always opposite (one 0, one 1)
        - Perfect anti-correlation
        - Odd number of 1's
    
    Measurement Outcomes:
        50% get |01⟩
        50% get |10⟩
        0% get |00⟩ or |11⟩
    
    Key Point:
        If measure q0=0, then q1=1 (opposite)
        If measure q0=1, then q1=0 (opposite)
    
    Property:
        Odd parity
        "+" indicates symmetric
    
    Use Cases:
        - Quantum cryptography variant
        - Bell test implementations
        - Quantum repeaters

4. |Psi-⟩ = (|01⟩ - |10⟩)/√2
    
    Creation Circuit:
        qc.x(1)       # X gate on qubit 1
        qc.h(0)       # Hadamard on qubit 0
        qc.z(0)       # Z gate on qubit 0
        qc.cx(0, 1)   # CNOT
    
    State Evolution:
        |00⟩ →[X] → |01⟩ →[H] → (|01⟩ + |11⟩)/√2 →[Z] → (|01⟩ - |11⟩)/√2 →[CX] → (|01⟩ - |10⟩)/√2
    
    Distinguishing Feature:
        - Opposite parity from |Psi+⟩
        - Same measurements (|01⟩, |10⟩)
        - Different phase
    
    Measurement Outcomes:
        50% get |01⟩
        50% get |10⟩
        All measurement identical to |Psi+⟩
    
    Property:
        Odd parity
        "-" indicates opposite phase
    
    Use Cases:
        - Phase error correction
        - Advanced quantum algorithms

Bell State Comparison Table:
    
    State | Outcomes      | Parity | Sign | Correlation
    ------|---------------|--------|------|-------------------
    Phi+ | 00, 11 (50%)  | Even   | +    | Same
    Phi- | 00, 11 (50%)  | Even   | -    | Same (phase diff)
    Psi+ | 01, 10 (50%)  | Odd    | +    | Opposite
    Psi- | 01, 10 (50%)  | Odd    | -    | Opposite (phase diff)

Key Features in Common:
    
    1. All are maximally entangled
    2. Any measurement outcome only 50% likely
    3. Measurement of one fully determines other
    4. Cannot be factored into individual qubits
    5. Violate Bell inequality (non-local)
    6. Two identical to two different by phase only

Bell's Theorem:
    
    What Bell Showed:
        Classical hidden variable theory cannot explain
        quantum correlations
    
    Bell Inequality:
        Classical systems: satisfy certain inequalities
        Quantum systems: can violate these inequalities
    
    Experimental Fact:
        Nature violates Bell inequalities
        Confirms quantum mechanics
        Non-local correlations are real
        This is why Bell uses EPR pairs for test
    
    Implications:
        - No local hidden variables
        - Quantum correlations are special
        - Foundation for quantum computing
        - Foundation for quantum cryptography

Bell Measurement (Bell State Analysis):
    
    Idea:
        Can distinguish all four Bell states
        Using two measurements
    
    Strategy:
        1. Apply inverse of creation circuit
        2. Measure result
        3. Different outcomes for different Bell states
    
    Why Important?
        - Proves entanglement
        - Used in quantum teleportation
        - Necessary for quantum error correction
        - Validates quantum computing

CNOT Creation Pattern:
    
    All Bell states use: H(q0) + CNOT(q0, q1) + modifications
    
    Modifications:
        Phi+: standard
        Phi-: add Z to q0 first
        Psi+: add X to q1 first
        Psi-: add X to q1 first AND Z to q0
    
    This pattern important for implementations

Entanglement Swapping:
    
    Scenario:
        Alice has entangled pair (A, B)
        Bob has entangled pair (C, D)
    
    Bell Measurement:
        Alice measures (B, C)
    
    Result:
        A and D become entangled!
        Despite no direct interaction
    
    Application:
        - Quantum repeaters
        - Quantum networks
        - Distributed quantum computing

Requirements:
    - pip install qiskit qiskit-aer matplotlib

Usage:
    python Qiskit19_Bell_States.py

Output:
    - All four Bell states and measurement results
    - Statevector verification of |Phi+⟩
    - Entanglement demonstration (perfect correlation)

Key Takeaways:
    - Bell states are maximally entangled
    - Four states: two parities × two signs
    - Measurement always correlated
    - Phase differences invisible to measurement
    - Fundamental resource for quantum information
    - Foundation of many quantum algorithms
    - Violation of Bell inequality proves quantum nature
"""

from qiskit import QuantumCircuit  # Import QuantumCircuit for building quantum circuits
from qiskit_aer import AerSimulator  # Import classical simulator for quantum circuits
from qiskit.visualization import plot_histogram  # Import histogram visualization (for potential use)
import matplotlib.pyplot as plt  # Import matplotlib for plotting (if needed)
 
# ════════════════════════════════════════════════════════════════════════════
# Initialize simulators
# - AerSimulator(): default simulator (uses shot-based method)
# - AerSimulator(method='statevector'): exact statevector method for precise visualization
# ════════════════════════════════════════════════════════════════════════════
sim = AerSimulator()
 
def make_bell_state(phi_plus=True, psi=False, minus=False):
    """
    Create a Bell state circuit with specified configuration.
    
    Parameters:
        phi_plus (bool): default True (Phi states)
        psi (bool): if True, use Psi states
        minus (bool): if True, add phase flip for minus variants
    
    Returns:
        QuantumCircuit: circuit that creates the specified Bell state
    
    Bell State Summary:
        |Φ+⟩ = (|00⟩ + |11⟩)/√2  [phi_plus=True, minus=False]
        |Φ-⟩ = (|00⟩ - |11⟩)/√2  [phi_plus=True, minus=True]
        |Ψ+⟩ = (|01⟩ + |10⟩)/√2  [psi=True, minus=False]
        |Ψ-⟩ = (|01⟩ - |10⟩)/√2  [psi=True, minus=True]
    """
    qc = QuantumCircuit(2, 2)  # Create 2-qubit, 2-classical-bit circuit
    if psi:   qc.x(1)  # For Psi states: flip qubit 1 first
                       # - X gate: |0⟩ → |1⟩ (NOT operation)
                       # - Prepares |10⟩ instead of |00⟩ initial state
    qc.h(0)  # Apply Hadamard to qubit 0
             # - Creates superposition: (|0⟩ + |1⟩)/√2
             # - Next CNOT will entangle with qubit 1
    if minus: qc.z(0)  # For minus variants: apply phase flip to qubit 0
                       # - Z gate: |0⟩ → |0⟩, |1⟩ → -|1⟩
                       # - Introduces relative phase in superposition
                       # - Changes (|00⟩ + |11⟩)/√2 to (|00⟩ - |11⟩)/√2
    qc.cx(0, 1)  # Apply CNOT: control=qubit 0, target=qubit 1
                 # - Entangles the two qubits
                 # - If q0=|0⟩, q1 unchanged
                 # - If q0=|1⟩, q1 flipped
                 # - Creates correlations: if q0 is |0⟩, q1 is also |0⟩; if q0 is |1⟩, q1 is also |1⟩
    return qc  # Return completed Bell state circuit
 
# ── All four Bell States ──────────────────────────────────────────────────
# PURPOSE:
#   Create all 4 maximally entangled Bell states
#   Demonstrate different correlation and phase patterns
# ─────────────────────────────────────────────────────────────────────────
bell_circuits = {  # Dictionary mapping Bell state names to circuits
    '|Φ+⟩ = (|00⟩+|11⟩)/√2': make_bell_state(),  # Phi+: no modifications
                                                  # - make_bell_state(phi_plus=True, psi=False, minus=False)
                                                  # - Creates equal superposition of |00⟩ and |11⟩
    '|Φ-⟩ = (|00⟩-|11⟩)/√2': make_bell_state(minus=True),  # Phi-: with phase flip
                                                            # - make_bell_state(phi_plus=True, psi=False, minus=True)
                                                            # - Relative phase: between |00⟩ and |11⟩ is π
    '|Ψ+⟩ = (|01⟩+|10⟩)/√2': make_bell_state(psi=True),  # Psi+: with X flip on q1
                                                          # - make_bell_state(phi_plus=True, psi=True, minus=False)
                                                          # - Creates entanglement with opposite correlations
    '|Ψ-⟩ = (|01⟩-|10⟩)/√2': make_bell_state(psi=True, minus=True),  # Psi-: X and Z flips
                                                                      # - make_bell_state(phi_plus=True, psi=True, minus=True)
                                                                      # - Maximum entanglement with phase AND anti-correlation
}
 
print("=== Bell State Circuits & Measurement Results ===\n")
for name, qc in bell_circuits.items():  # Loop through each Bell state
    qc_m = qc.copy()  # Copy circuit to preserve original (avoid modifying during measurement)
                      # - Important: .copy() creates independent copy
                      # - Original circuit remains unchanged
    qc_m.measure([0, 1], [0, 1])  # Add measurement to copy
                                  # - Measure qubit 0 → classical bit 0
                                  # - Measure qubit 1 → classical bit 1
    counts = sim.run(qc_m, shots=2048).result().get_counts()  # Run 2048 shots
                                                              # - Statistical sampling of Bell state
                                                              # - Will show correlations
    print(f"  {name}")  # Print Bell state name
    print(f"    Counts: {counts}")  # Print measurement statistics
    print()  # Blank line for readability
 
# ── Verify entanglement using statevectors ────────────────────────────────
# PURPOSE:
#   Show exact quantum state of |Φ+⟩ using statevector simulator
#   Verify equal superposition of |00⟩ and |11⟩
#   Display amplitude and probability for each basis state
# ─────────────────────────────────────────────────────────────────────────
sim_sv = AerSimulator(method='statevector')  # Create statevector simulator
                                            # - method='statevector': exact computation (not shot-based)
                                            # - No statistical noise, perfect precision
print("=== Statevector Verification of |Φ+⟩ ===")
qc_sv = make_bell_state()  # Create |Φ+⟩ circuit
qc_sv.save_statevector()  # Add instruction to save statevector
                          # - .save_statevector(): appends special instruction
                          # - Simulator will return full state vector (not measurement results)
sv = sim_sv.run(qc_sv).result().get_statevector()  # Execute and extract statevector
                                                   # - Returns array of 4 complex numbers (one per basis state)
                                                   # - Index 0: coefficient of |00⟩
                                                   # - Index 1: coefficient of |01⟩
                                                   # - Index 2: coefficient of |10⟩
                                                   # - Index 3: coefficient of |11⟩
basis = ['|00⟩', '|01⟩', '|10⟩', '|11⟩']  # Label for each basis state
                                           # - 4 possible outcomes for 2 qubits
for label, amp in zip(basis, sv):  # Loop through basis states and amplitudes
                                   # - zip(): pair each label with corresponding amplitude
                                   # - label: e.g., '|00⟩'
                                   # - amp: complex number (e.g., 0.707 + 0j)
    print(f"  {label}: {amp:.4f}  (prob={abs(amp)**2:.4f})")  # Print amplitude and probability
                                                             # - {amp:.4f}: amplitude formatted to 4 decimals
                                                             # - abs(amp)**2: convert amplitude to probability
                                                             # - For |Φ+⟩: |00⟩ and |11⟩ each have prob ≈ 0.5
                                                             # - |01⟩ and |10⟩ have prob ≈ 0
 
# ── Demonstrate non-classical correlations ────────────────────────────────
# PURPOSE:
#   Empirically verify multi-qubit quantum entanglement
#   Show that measurement results are always correlated
#   Demonstrate that no classical hidden variables can explain the results
# ─────────────────────────────────────────────────────────────────────────
print("\n=== Entanglement Demonstration ===")
print("In |Φ+⟩: whenever qubit 0 = 0, qubit 1 = 0 (always correlated)")  # Explain expected behavior
                                                                         # - |Φ+⟩ superposition of |00⟩ and |11⟩ only
                                                                         # - Never |01⟩ or |10⟩
qc_demo = make_bell_state()  # Create fresh |Φ+⟩ circuit
qc_demo.measure([0, 1], [0, 1])  # Add measurement
counts = sim.run(qc_demo, shots=1024).result().get_counts()  # Run 1024 shots for correlation analysis
                                                             # - Large sample for accurate statistics
same = counts.get('00', 0) + counts.get('11', 0)  # Count correlated outcomes
                                                  # - '00': both qubits measured as 0
                                                  # - '11': both qubits measured as 1
                                                  # - These should dominate in |Φ+⟩
diff = counts.get('01', 0) + counts.get('10', 0)  # Count anti-correlated outcomes
                                                  # - '01': q0=0 but q1=1
                                                  # - '10': q0=1 but q1=0
                                                  # - These should NOT occur in |Φ+⟩ (or very rarely due to noise)
print(f"  Correlated outcomes (00 or 11): {same}/1024 = {same/10.24:.1f}%")  # Print correlated percentage
                                                                            # - Expected: ≈100% (1024/1024)
                                                                            # - Actual: slightly less due to noise
print(f"  Anti-correlated    (01 or 10): {diff}/1024 = {diff/10.24:.1f}%")  # Print anti-correlated percentage
                                                                           # - Expected: ≈0% (0/1024)
                                                                           # - This proves entanglement!