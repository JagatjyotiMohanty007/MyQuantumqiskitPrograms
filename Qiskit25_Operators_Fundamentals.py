"""
Section 4: Operators
File 25: Quantum Operators Fundamentals
Author: Qiskit Learning Path
Description: Introduction to quantum operators and their properties.
"""

from qiskit import QuantumCircuit, QuantumRegister
import numpy as np

print("=" * 60)
print("SECTION 4.1: QUANTUM OPERATORS FUNDAMENTALS")
print("=" * 60)

# ============================================================================
# 1. WHAT ARE QUANTUM OPERATORS?
# ============================================================================
print("\n1. QUANTUM OPERATORS DEFINITION")
print("-" * 60)
print("Quantum operators are linear transformations on quantum states")
print("Properties:")
print("  - Unitary: U†U = I (preserve probability)")
print("  - Reversible: Always have inverse U†")
print("  - Represented as matrices")
print("  - Act on quantum state vectors")

# ============================================================================
# 2. BASIC OPERATORS AS MATRICES
# ============================================================================
print("\n2. FUNDAMENTAL QUANTUM OPERATORS")
print("-" * 60)

# Pauli Matrices
I = np.array([[1, 0], [0, 1]], dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)

print("Identity (I):")
print(I)
print("\nPauli-X (NOT gate):")
print(X)
print("\nPauli-Y:")
print(Y)
print("\nPauli-Z:")
print(Z)

# ============================================================================
# 3. HADAMARD OPERATOR
# ============================================================================
print("\n3. HADAMARD OPERATOR")
print("-" * 60)

H = (1/np.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype=complex)
print("Hadamard (H):")
print(H)
print("Creates superposition: H|0⟩ = (|0⟩ + |1⟩)/√2")

# ============================================================================
# 4. PHASE OPERATORS
# ============================================================================
print("\n4. PHASE OPERATORS")
print("-" * 60)

S = np.array([[1, 0], [0, 1j]], dtype=complex)
T = np.array([[1, 0], [0, np.exp(1j * np.pi / 4)]], dtype=complex)

print("S gate (90° phase):")
print(S)
print("\nT gate (45° phase):")
print(T)

# ============================================================================
# 5. CONTROLLED OPERATORS
# ============================================================================
print("\n5. CONTROLLED OPERATORS")
print("-" * 60)

# CNOT (Controlled-X)
CNOT = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1],
    [0, 0, 1, 0]
], dtype=complex)

print("CNOT (Controlled-NOT) - 2-qubit gate:")
print(CNOT)
print("Flips target qubit if control qubit is |1⟩")

# ============================================================================
# 6. OPERATOR PROPERTIES
# ============================================================================
print("\n6. OPERATOR PROPERTIES")
print("-" * 60)

# Check unitarity of Hadamard
H_dagger = np.conj(H.T)
product = H @ H_dagger
print("Hadamard is unitary: H†H = I?")
print(f"H † H = I? Close to identity: {np.allclose(product, I)}")

# Check Pauli matrices are Hermitian
print("\nPauli-X is Hermitian (X† = X)?")
print(f"X† = X? {np.allclose(np.conj(X.T), X)}")

# ============================================================================
# 7. OPERATOR COMBINATIONS
# ============================================================================
print("\n7. COMBINING OPERATORS")
print("-" * 60)

# Tensor product (multi-qubit)
two_qubit_II = np.kron(I, I)
two_qubit_IX = np.kron(I, X)
two_qubit_XI = np.kron(X, I)
two_qubit_XX = np.kron(X, X)

print(f"Two-qubit I⊗I shape: {two_qubit_II.shape}")
print(f"Two-qubit X⊗I shape: {two_qubit_XI.shape}")

# ============================================================================
# 8. OPERATOR ACTIONS ON STATES
# ============================================================================
print("\n8. OPERATORS ACTING ON STATES")
print("-" * 60)

# State vectors
state_0 = np.array([[1], [0]], dtype=complex)  # |0⟩
state_1 = np.array([[0], [1]], dtype=complex)  # |1⟩

print("|0⟩ state:")
print(state_0.T)

# Apply X operator
result_X_0 = X @ state_0
print("\nX|0⟩ =")
print(result_X_0.T)
print("(Same as |1⟩)")

# Apply H operator
result_H_0 = H @ state_0
print("\nH|0⟩ =")
print(result_H_0.T)
print("(Superposition state)")

# ============================================================================
# 9. OPERATOR IMPLEMENTATION IN QISKIT
# ============================================================================
print("\n9. USING OPERATORS IN QISKIT CIRCUITS")
print("-" * 60)

qc = QuantumCircuit(3, name='Operator Example')

# Single-qubit operators
qc.x(0)      # Pauli-X on qubit 0
qc.y(1)      # Pauli-Y on qubit 1
qc.z(2)      # Pauli-Z on qubit 2
qc.h(0)      # Hadamard on qubit 0
qc.s(1)      # S gate on qubit 1
qc.t(2)      # T gate on qubit 2

print(f"Circuit with operators:\n{qc}")

# Multi-qubit operators
qc2 = QuantumCircuit(3)
qc2.cx(0, 1)  # CNOT: control=0, target=1
qc2.cx(1, 2)  # CNOT: control=1, target=2

print(f"\nMulti-qubit operators:\n{qc2}")

# ============================================================================
# 10. COMMON OPERATOR REFERENCE
# ============================================================================
print("\n10. COMMON OPERATORS REFERENCE")
print("-" * 60)

operators = {
    "I (Identity)": "No operation",
    "X (Pauli-X)": "Bit flip",
    "Y (Pauli-Y)": "Bit and phase flip",
    "Z (Pauli-Z)": "Phase flip",
    "H (Hadamard)": "Superposition creation",
    "S (Phase)": "90° phase gate",
    "T (T gate)": "45° phase gate",
    "CX (CNOT)": "Controlled-X",
    "CZ": "Controlled-Z",
    "SWAP": "Exchange qubits"
}

for op, desc in operators.items():
    print(f"  {op}: {desc}")

print("\n" + "=" * 60)
print("END OF SECTION 4.1")
print("=" * 60)
