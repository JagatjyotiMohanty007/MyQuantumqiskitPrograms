"""
Section 8: Functions & Programming
File 40: Defining and Using Functions
Author: Qiskit Learning Path
Description: Function definition, parameters, and best practices in quantum programming.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 8.1: FUNCTIONS & PROGRAMMING")
print("=" * 60)

# ============================================================================
# 1. BASIC FUNCTION DEFINITION
# ============================================================================
print("\n1. BASIC FUNCTION DEFINITION")
print("-" * 60)

def create_hadamard_circuit(n_qubits):
    """Simple function to create a Hadamard circuit"""
    qc = QuantumCircuit(n_qubits)
    for i in range(n_qubits):
        qc.h(i)
    return qc

# Use the function
qc1 = create_hadamard_circuit(3)
print("Hadamard circuit (3 qubits):")
print(qc1)

# ============================================================================
# 2. FUNCTIONS WITH MULTIPLE PARAMETERS
# ============================================================================
print("\n2. FUNCTIONS WITH MULTIPLE PARAMETERS")
print("-" * 60)

def rotation_circuit(n_qubits, angles, axis='y'):
    """Apply rotation gates with specified angles"""
    qc = QuantumCircuit(n_qubits)
    
    for i, angle in enumerate(angles):
        if axis == 'x':
            qc.rx(angle, i)
        elif axis == 'y':
            qc.ry(angle, i)
        elif axis == 'z':
            qc.rz(angle, i)
    
    return qc

# Use with different parameters
angles = [np.pi/4, np.pi/3, np.pi/6]
qc_rot = rotation_circuit(3, angles, 'y')
print("Rotation circuit:")
print(qc_rot)

# ============================================================================
# 3. FUNCTIONS RETURNING MULTIPLE VALUES
# ============================================================================
print("\n3. FUNCTIONS WITH MULTIPLE RETURNS")
print("-" * 60)

def circuit_analysis(qc):
    """Analyze circuit and return multiple metrics"""
    size = qc.size()
    depth = qc.depth()
    num_qubits = qc.num_qubits
    gate_count = qc.count_ops()
    
    return size, depth, num_qubits, gate_count

# Use function
qc_test = create_hadamard_circuit(4)
size, depth, qubits, gates = circuit_analysis(qc_test)

print(f"Circuit analysis:")
print(f"  Size: {size}")
print(f"  Depth: {depth}")
print(f"  Qubits: {qubits}")
print(f"  Gates: {gates}")

# ============================================================================
# 4. OPTIONAL PARAMETERS
# ============================================================================
print("\n4. OPTIONAL PARAMETERS")
print("-" * 60)

def build_ansatz(n_qubits, layers=1, entangle=True, measure=False):
    """Build variational ansatz with optional features"""
    qc = QuantumCircuit(n_qubits)
    
    # Single-qubit rotations
    for _ in range(layers):
        for q in range(n_qubits):
            qc.ry(np.pi/4, q)
        
        # Optional entanglement
        if entangle:
            for q in range(n_qubits - 1):
                qc.cx(q, q+1)
    
    # Optional measurement
    if measure:
        qc.measure(range(n_qubits), range(n_qubits))
    
    return qc

# Test different options
qc_simple = build_ansatz(2)
qc_complex = build_ansatz(2, layers=2, entangle=True, measure=True)

print("Simple ansatz (2 qubits, 1 layer):")
print(f"  Size: {qc_simple.size()}")

print("Complex ansatz (2 qubits, 2 layers, entanglement, measurement):")
print(f"  Size: {qc_complex.size()}")

# ============================================================================
# 5. DEFAULT PARAMETER VALUES
# ============================================================================
print("\n5. DEFAULT PARAMETER VALUES")
print("-" * 60)

def prepare_state(n_qubits=3, superposition=True, seed=42):
    """Prepare quantum state with defaults"""
    np.random.seed(seed)
    qc = QuantumCircuit(n_qubits)
    
    if superposition:
        qc.h(range(n_qubits))
    else:
        # Specific state
        qc.x(0)  # Set to |100...0⟩
    
    return qc

# Use with defaults
qc_default = prepare_state()
print(f"Default state preparation: {qc_default.num_qubits} qubits")

# Override defaults
qc_custom = prepare_state(n_qubits=5, superposition=False, seed=123)
print(f"Custom state preparation: {qc_custom.num_qubits} qubits")

# ============================================================================
# 6. POSITIONAL VS KEYWORD ARGUMENTS
# ============================================================================
print("\n6. POSITIONAL VS KEYWORD ARGUMENTS")
print("-" * 60)

def entangle_qubits(qc, control, target, gate_type='cx'):
    """Apply two-qubit gate (positional and keyword args)"""
    if gate_type == 'cx':
        qc.cx(control, target)
    elif gate_type == 'cz':
        qc.cz(control, target)
    elif gate_type == 'swap':
        qc.swap(control, target)
    
    return qc

# Positional: function(arg1, arg2)
qc1 = QuantumCircuit(2)
qc1 = entangle_qubits(qc1, 0, 1)
print("Positional arguments: entangle_qubits(qc, 0, 1)")

# Keyword: function(arg1, arg2, keyword=value)
qc2 = QuantumCircuit(2)
qc2 = entangle_qubits(qc2, 0, 1, gate_type='cz')
print("Keyword argument: entangle_qubits(qc, 0, 1, gate_type='cz')")

# ============================================================================
# 7. *ARGS AND **KWARGS
# ============================================================================
print("\n7. VARIABLE ARGUMENTS (*ARGS, **KWARGS)")
print("-" * 60)

def apply_gates(qc, *qubits, **gate_info):
    """Apply gates to multiple qubits with flexible specification"""
    gate_type = gate_info.get('gate', 'h')
    angle = gate_info.get('angle', None)
    
    for q in qubits:
        if gate_type == 'h':
            qc.h(q)
        elif gate_type == 'x':
            qc.x(q)
        elif gate_type == 'ry' and angle:
            qc.ry(angle, q)
    
    return qc

# Use with variable arguments
qc_var = QuantumCircuit(4)
qc_var = apply_gates(qc_var, 0, 1, 2, gate='h')
print(f"Applied H to qubits 0,1,2")

qc_var2 = QuantumCircuit(3)
qc_var2 = apply_gates(qc_var2, 0, 1, gate='ry', angle=np.pi/4)
print(f"Applied RY(π/4) to qubits 0,1")

# ============================================================================
# 8. RECURSIVE FUNCTIONS
# ============================================================================
print("\n8. RECURSIVE FUNCTIONS")
print("-" * 60)

def build_tree_entanglement(n, qc=None):
    """Recursively build tree-like entanglement pattern"""
    if qc is None:
        qc = QuantumCircuit(2**n)
    
    if n == 1:
        # Base case: single CNOT
        qc.cx(0, 1)
        return qc
    else:
        # Recursive case
        mid = 2**(n-1)
        qc.cx(mid, mid+1)
        return qc

# Generate tree structure
qc_tree = build_tree_entanglement(2)
print(f"Tree entanglement pattern: {qc_tree.size()} gates")

# ============================================================================
# 9. LAMBDA FUNCTIONS
# ============================================================================
print("\n9. LAMBDA FUNCTIONS")
print("-" * 60)

# Create simple gate functions using lambda
h_gate = lambda qc, q: qc.h(q)
x_gate = lambda qc, q: qc.x(q)
rotate = lambda qc, angle, q: qc.ry(angle, q)

# Use lambda functions
qc_lambda = QuantumCircuit(2)
h_gate(qc_lambda, 0)
x_gate(qc_lambda, 1)
rotate(qc_lambda, np.pi/4, 0)

print("Circuit built with lambda functions:")
print(qc_lambda)

# ============================================================================
# 10. PRACTICAL: COMPLETE FUNCTION-BASED WORKFLOW
# ============================================================================
print("\n10. PRACTICAL: COMPLETE WORKFLOW")
print("-" * 60)

def workflow(n_qubits, strategy='standard'):
    """Complete quantum algorithm workflow"""
    
    # Step 1: Prepare
    qc = QuantumCircuit(n_qubits, n_qubits)
    
    if strategy == 'standard':
        qc.h(range(n_qubits))
    elif strategy == 'alternating':
        for i in range(n_qubits):
            if i % 2 == 0:
                qc.h(i)
            else:
                qc.x(i)
    
    # Step 2: Entangle
    for i in range(n_qubits - 1):
        qc.cx(i, i+1)
    
    # Step 3: Measure
    qc.measure(range(n_qubits), range(n_qubits))
    
    # Step 4: Simulate
    simulator = AerSimulator()
    result = simulator.run(qc, shots=100).result()
    counts = result.get_counts()
    
    return counts

# Run workflow
print("Running workflow (3 qubits, standard strategy):")
counts = workflow(3, strategy='standard')
print(f"Measurement results: {dict(list(counts.items())[:3])}...")

print("\n" + "=" * 60)
print("END OF SECTION 8.1")
print("=" * 60)
