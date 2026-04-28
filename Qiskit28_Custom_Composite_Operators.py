"""
Section 4: Operators
File 28: Custom and Composite Operators
Author: Qiskit Learning Path
Description: Creating custom operators and composing them together.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 4.4: CUSTOM AND COMPOSITE OPERATORS")
print("=" * 60)

# ============================================================================
# 1. OPERATOR DECOMPOSITION
# ============================================================================
print("\n1. OPERATOR DECOMPOSITION")
print("-" * 60)
print("Any single-qubit unitary can be decomposed as:")
print("  U = e^(iα) RZ(β) RY(γ) RZ(δ)")
print("This is the Z-Y-Z decomposition")

# ============================================================================
# 2. CREATING CUSTOM UNITARY GATES
# ============================================================================
print("\n2. CUSTOM UNITARY GATES")
print("-" * 60)

# Define custom unitary matrix (must be unitary)
# Simple example: π/8 rotation around Z
angle = np.pi / 8
custom_unitary = np.array([
    [np.exp(-1j * angle / 2), 0],
    [0, np.exp(1j * angle / 2)]
], dtype=complex)

print(f"Custom unitary matrix (rotation by π/8):")
print(custom_unitary)

# Verify it's unitary
U_dagger = np.conj(custom_unitary.T)
product = custom_unitary @ U_dagger
print(f"\nIs unitary? U†U ≈ I: {np.allclose(product, np.eye(2))}")

# ============================================================================
# 3. USING CUSTOM GATES IN CIRCUITS
# ============================================================================
print("\n3. APPLYING CUSTOM GATES")
print("-" * 60)

qc_custom = QuantumCircuit(1)

# Define as unitary on the circuit
qc_custom.unitary(custom_unitary, [0], label='Custom')

print(f"Circuit with custom gate:\n{qc_custom}")

# ============================================================================
# 4. COMPOSITE GATES (Subcircuits)
# ============================================================================
print("\n4. COMPOSITE GATES")
print("-" * 60)

# Define a subcircuit (composite gate)
def create_bell_circuit():
    """Create a Bell state preparation circuit"""
    qc = QuantumCircuit(2, name='BellState')
    qc.h(0)
    qc.cx(0, 1)
    return qc

# Use the composite gate
qc_composite = QuantumCircuit(3)
bell = create_bell_circuit()

# Add the subcircuit
qc_composite.append(bell, [0, 1])  # Apply on qubits 0,1
qc_composite.x(2)                  # Additional gate on qubit 2

print(f"Circuit with composite gate:\n{qc_composite}")

# ============================================================================
# 5. GATE CHAINING (Gate Sequences)
# ============================================================================
print("\n5. GATE CHAINING")
print("-" * 60)

def paulix_gate():
    """Create X gate as a circuit"""
    qc = QuantumCircuit(1, name='X')
    qc.x(0)
    return qc

def hadamard_gate():
    """Create H gate as a circuit"""
    qc = QuantumCircuit(1, name='H')
    qc.h(0)
    return qc

# Compose gates
qc_chain = QuantumCircuit(2)
qc_chain.append(paulix_gate(), [0])
qc_chain.append(hadamard_gate(), [1])

print(f"Chained gates:\n{qc_chain}")

# ============================================================================
# 6. PARAMETERIZED GATES
# ============================================================================
print("\n6. PARAMETERIZED GATES")
print("-" * 60)

from qiskit.circuit import Parameter

# Define parameters
theta = Parameter('θ')
phi = Parameter('φ')

qc_param = QuantumCircuit(2)
qc_param.ry(theta, 0)
qc_param.rz(phi, 1)

print(f"Parameterized circuit:\n{qc_param}")

# Bind parameters to values
# qc_bound = qc_param.bind_parameters({theta: np.pi/4, phi: np.pi/2})
qc_bound = qc_param.assign_parameters({theta: np.pi/4, phi: np.pi/2})
print(f"\nBound circuit:\n{qc_bound}")

# ============================================================================
# 7. INVERSE OPERATIONS
# ============================================================================
print("\n7. INVERSE OPERATIONS")
print("-" * 60)

qc_forward = QuantumCircuit(2)
qc_forward.h([0, 1])
qc_forward.cx(0, 1)

print(f"Forward circuit:\n{qc_forward}")

# Get inverse
qc_inverse = qc_forward.inverse()
print(f"\nInverse circuit:\n{qc_inverse}")

# ============================================================================
# 8. POWER OPERATIONS
# ============================================================================
print("\n8. POWER OPERATIONS")
print("-" * 60)

qc_base = QuantumCircuit(1)
qc_base.h(0)

# Apply gate twice
qc_power2 = qc_base.power(2)
print(f"Hadamard^2 (should be identity):\n{qc_power2}")

# ============================================================================
# 9. CONTROLLED CUSTOM GATES
# ============================================================================
print("\n9. CONTROLLED CUSTOM GATES")
print("-" * 60)

# Define base circuit
base_unitary = np.array([
    [1, 0],
    [0, np.exp(1j * np.pi / 3)]
], dtype=complex)

qc_controlled = QuantumCircuit(2)
qc_controlled.unitary(base_unitary, [1])
# Control could be added with control() method in newer Qiskit versions

print(f"Base gate circuit:\n{qc_controlled}")

# ============================================================================
# 10. COMPOSING OPERATORS EXAMPLE
# ============================================================================
print("\n10. COMPLETE COMPOSITE EXAMPLE")
print("-" * 60)

# Define reusable gate sequences
def prepare_state():
    """Prepare an initial state"""
    qc = QuantumCircuit(2, name='Prepare')
    qc.h([0, 1])
    return qc

def apply_phase():
    """Apply phase correction"""
    qc = QuantumCircuit(2, name='Phase')
    qc.s([0, 1])
    return qc

def read_out():
    """Read out qubits"""
    qc = QuantumCircuit(2, 2, name='Readout')
    qc.measure([0, 1], [0, 1])
    return qc

# Compose into complete circuit
qc_final = QuantumCircuit(2, 2)
qc_final.append(prepare_state(), [0, 1])
qc_final.append(apply_phase(), [0, 1])
qc_final.append(read_out(), [0, 1])

print(f"Composite circuit:\n{qc_final}")

# Run simulation
simulator = AerSimulator()
result = simulator.run(qc_final, shots=100).result()
counts = result.get_counts()
print(f"\nMeasurement results: {counts}")

print("\n" + "=" * 60)
print("END OF SECTION 4.4")
print("=" * 60)
