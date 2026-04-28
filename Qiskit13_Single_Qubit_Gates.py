"""Qiskit File 13: Single-Qubit Gates - H, X, Y, Z, S, T

Module: single_qubit_gates
Description:
    This module explores all fundamental single-qubit quantum gates.
    Each gate is a 2x2 unitary matrix that rotates the qubit state.

Key Concept: Bloch Sphere
    - Quantum states represented as points on unit sphere
    - |0⟩ at north pole (0, 0, 1)
    - |1⟩ at south pole (0, 0, -1)
    - |+⟩ at east pole (1, 0, 0)
    - Gates rotate state around sphere axes

The Six Fundamental Single-Qubit Gates:

1. Hadamard Gate (H)
    
    Matrix:
        H = (1/√2) * [[1,  1],
                         [1, -1]]
    
    Effect on Basis States:
        H|0⟩ = (|0⟩ + |1⟩)/√2     # Superposition
        H|1⟩ = (|0⟩ - |1⟩)/√2     # Anti-superposition
    
    Rotation: π rotation around [1,1,0]/√2 axis
    
    Key Property:
        H*H = I (applying twice = identity)
        H is self-inverse
    
    Use Cases:
        - Create superposition
        - Switch between computational and Hadamard basis
        - Almost every quantum algorithm uses H

2. Pauli-X Gate (X) - Bit Flip or NOT Gate
    
    Matrix:
        X = [[0, 1],
             [1, 0]]
    
    Effect:
        X|0⟩ = |1⟩        # Flip 0 to 1
        X|1⟩ = |0⟩        # Flip 1 to 0
    
    Rotation: π rotation around X-axis (Bloch sphere)
    
    Classical Analogy:
        X gate = Bit flip (like NOT in classical logic)
    
    Use Cases:
        - Initialize qubit in |1⟩ state
        - Controlled phase flip
        - Classical information encoding

3. Pauli-Y Gate (Y)
    
    Matrix:
        Y = [[0, -i],
             [i,  0]]
    
    Effect:
        Y|0⟩ = i|1⟩       # Bit flip + phase
        Y|1⟩ = -i|0⟩      # Bit flip + phase
    
    Rotation: π rotation around Y-axis (Bloch sphere)
    
    Key Property:
        Y = X*Z (composition of X and Z gates)
    
    Use Cases:
        - Less common than X or Z
        - Combined rotations
        - Phase-sensitive operations

4. Pauli-Z Gate (Z) - Phase Flip
    
    Matrix:
        Z = [[1,  0],
             [0, -1]]
    
    Effect:
        Z|0⟩ = |0⟩        # No change
        Z|1⟩ = -|1⟩       # Phase shift by π
    
    Bloch Effect:
        Z|+⟩ = |-⟩        # Changes |+⟩ to |-⟩ (opposite direction)
    
    Rotation: π rotation around Z-axis (computational basis)
    
    Use Cases:
        - Apply phase shifts
        - Z-basis measurements
        - Quantum error correction

5. S Gate (Phase Gate)
    
    Matrix:
        S = [[1, 0],
             [0, i]]
    
    Effect:
        S|0⟩ = |0⟩
        S|1⟩ = i|1⟩       # Phase shift by π/2
    
    Rotation: π/2 rotation around Z-axis
    
    Key Property:
        S*S = Z (two S gates = Z gate)
        S = √Z
    
    Use Cases:
        - Finer phase control
        - Building phase rotations
        - Resource-efficient circuits

6. T Gate (π/8 gate)
    
    Matrix:
        T = [[1,     0],
             [0, e^(iπ/4)]]
    
    Effect:
        T|0⟩ = |0⟩
        T|1⟩ = e^(iπ/4)|1⟩   # Phase shift by π/4
    
    Rotation: π/4 rotation around Z-axis
    
    Key Property:
        T*T = S (two T gates = S gate)
        T = √S
    
    Use Cases:
        - Even finer phase control
        - T-count important for quantum algorithms
        - Magic state distillation

Comparison Table:
    
    Gate | Rotation Axis | Angle | Phase Effect | Primary Use
    -----|---------------|-------|--------------|------------------
      H  | [1,1,0]/√2√2 | π    | Both         | Superposition
      X  | X-axis        | π    | None         | Bit flip
      Y  | Y-axis        | π    | Phases       | Combined ops
      Z  | Z-axis        | π    | Both         | Phase shift
      S  | Z-axis        | π/2  | Phase        | Slow phase
      T  | Z-axis        | π/4  | Fine phase   | Algorithm phases

Gate Combinations:
    
    XYZ Pauli Matrices:
        {X, Y, Z} form the Pauli group
        Any permutation of axes: fundamental for quantum computing
    
    Phase Gates (S, T, S†, T†):
        Rotation gates: all Z-axis rotations
        T is universal with other gates

Universality:
    - H + T gates form universal gate set
    - Can approximate any unitary operation
    - Basis for fault-tolerant quantum computing

Rotation Gates (Bonus):
    - Rx(θ): X-axis rotation by θ: [[cos(θ/2), -i*sin(θ/2)], ...]
    - Ry(θ): Y-axis rotation by θ: [[cos(θ/2), -sin(θ/2)], ...]
    - Rz(θ): Z-axis rotation by θ: [[e^(-iθ/2), 0], [0, e^(iθ/2)]]
    Used for arbitrary rotations

Requirements:
    - pip install qiskit qiskit-aer matplotlib

Usage:
    python Qiskit13_Single_Qubit_Gates.py

Output:
    - Text circuit diagrams for each gate
    - Measurement results showing gate effects
    - Distribution for each gate (1024 shots)

Key Takeaways:
    - Each gate is π or π/2 rotation on Bloch sphere
    - Pauli gates {X, Y, Z} are fundamental
    - Phase gates {S, T} enable universal computation
    - Combinations create complex quantum algorithms
    - Understanding gates is foundation for algorithm design
"""

from qiskit import QuantumCircuit  # Circuit building class
from qiskit_aer import AerSimulator  # Quantum simulator
 
# ══ 3A: Hadamard Gate (H) ════════════════════════════════════════════════
# Create circuit for H gate: 1 qubit, 1 classical bit
qc_h = QuantumCircuit(1, 1)
# Apply Hadamard gate to qubit 0
# Effect: |0⟩ → (|0⟩+|1⟩)/√2 (equal superposition)
qc_h.h(0)
# Measure to collapse superposition to classical bit
qc_h.measure(0, 0)
 
# ══ 3B: Pauli-X Gate (NOT / Bit Flip) ════════════════════════════════════
# Create circuit for X gate
qc_x = QuantumCircuit(1, 1)
# Apply Pauli-X gate (NOT gate)
# Effect: |0⟩ → |1⟩ (flips qubit to opposite state)
qc_x.x(0)
# Measure result
qc_x.measure(0, 0)
 
# ══ 3C: Pauli-Y Gate ═════════════════════════════════════════════════════
# Create circuit for Y gate
qc_y = QuantumCircuit(1, 1)
# Apply Pauli-Y gate
# Effect: |0⟩ → i|1⟩ (bit flip + phase shift)
qc_y.y(0)
# Measure result
qc_y.measure(0, 0)
 
# ══ 3D: Pauli-Z Gate (Phase Flip) ════════════════════════════════════════
# Create circuit for Z gate
qc_z = QuantumCircuit(1, 1)
# First apply H gate to create superposition
# H|0⟩ = (|0⟩ + |1⟩)/√2 = |+⟩
qc_z.h(0)
# Apply Pauli-Z gate
# Effect on |+⟩: Z|+⟩ = |-⟩ (changes sign, not visible in measurement basis)
qc_z.z(0)
# Apply H gate again to rotate back to computational basis
# H|-⟩ maps back to measurable state
qc_z.h(0)
# Measure result
qc_z.measure(0, 0)
 
# ══ 3E: S Gate (Phase Gate, π/2) ═════════════════════════════════════════
# Create circuit for S gate
qc_s = QuantumCircuit(1, 1)
# Apply H to create superposition
qc_s.h(0)
# Apply S gate (π/2 phase shift)
# Effect: S|1⟩ = i|1⟩ (introduces π/2 phase)
qc_s.s(0)
# Apply H to rotate back
qc_s.h(0)
# Measure result
qc_s.measure(0, 0)
 
# ══ 3F: T Gate (π/8 gate, π/4 phase) ═════════════════════════════════════
# Create circuit for T gate
qc_t = QuantumCircuit(1, 1)
# Apply H to create superposition
qc_t.h(0)
# Apply T gate (π/4 phase shift)
# Effect: T|1⟩ = e^(iπ/4)|1⟩
qc_t.t(0)
# Apply T again (two T gates = S gate)
qc_t.t(0)
# Apply H to rotate back
qc_t.h(0)
# Measure result
qc_t.measure(0, 0)
 
# ══ 3G: Full demo circuit showing all gates on separate qubits ═══════════
# Create circuit with 6 qubits to demonstrate all gates
# Each qubit will have different gate applied
qc_all = QuantumCircuit(6, 6)

# Qubit 0: Hadamard (H) gate
# Creates superposition
qc_all.h(0)

# Qubit 1: Pauli-X (NOT) gate
# Flips from |0⟩ to |1⟩
qc_all.x(1)

# Qubit 2: Pauli-Y gate
# Bit flip + phase
qc_all.y(2)

# Qubit 3: Hadamard then Pauli-Z
# H creates superposition, Z applies phase
qc_all.h(3)
qc_all.z(3)

# Qubit 4: Hadamard then S gate
# H creates superposition, S applies π/2 phase
qc_all.h(4)
qc_all.s(4)

# Qubit 5: Hadamard then T gate
# H creates superposition, T applies π/4 phase
qc_all.h(5)
qc_all.t(5)

# Measure all 6 qubits into classical bits
qc_all.measure(range(6), range(6))
 
# Print circuit diagram
print("=== All Single-Qubit Gates Demo ===")
print(qc_all.draw(output='text'))
 
# Simulate all gates and collect results
sim = AerSimulator()

# List of gate names and circuits to simulate
# Each tuple: (name, circuit)
results = {}

# Simulate H gate
for name, circ in [('H', qc_h), ('X', qc_x), ('Y', qc_y),
                   ('Z', qc_z), ('S', qc_s), ('T', qc_t)]:
    # Run circuit 1024 times for statistics
    counts = sim.run(circ, shots=1024).result().get_counts()
    # Store results in dictionary
    results[name] = counts
    # Print results for each gate
    print(f"Gate {name}: {counts}")