"""
Section 8: Functions & Programming
File 41: Advanced Function Techniques
Author: Qiskit Learning Path
Description: Decorators, closures, and advanced function patterns.
"""

from qiskit import QuantumCircuit, QuantumRegister
from qiskit_aer import AerSimulator
import numpy as np
import time
from functools import wraps

print("=" * 60)
print("SECTION 8.2: ADVANCED FUNCTION TECHNIQUES")
print("=" * 60)

# ============================================================================
# 1. DECORATORS FOR FUNCTIONS
# ============================================================================
print("\n1. DECORATORS")
print("-" * 60)

def timing_decorator(func):
    """Decorator to measure execution time"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"  {func.__name__} took {elapsed*1000:.2f}ms")
        return result
    return wrapper

@timing_decorator
def create_complex_circuit(n_layers, n_qubits):
    """Create multi-layer circuit"""
    qc = QuantumCircuit(n_qubits)
    for layer in range(n_layers):
        for q in range(n_qubits):
            qc.ry(np.pi/4, q)
        for q in range(n_qubits-1):
            qc.cx(q, q+1)
    return qc

# Use decorated function
print("Creating circuit with timing:")
qc_timed = create_complex_circuit(3, 4)

# ============================================================================
# 2. CACHING DECORATOR
# ============================================================================
print("\n2. CACHING WITH FUNCTOOLS")
print("-" * 60)

from functools import lru_cache

@lru_cache(maxsize=128)
def get_standard_circuit(circuit_name):
    """Cached circuit generation"""
    circuits = {
        'bell': lambda: QuantumCircuit(2).h(0) or QuantumCircuit(2),
        'ghz': lambda: QuantumCircuit(3),
        'w': lambda: QuantumCircuit(3)
    }
    return circuits.get(circuit_name, QuantumCircuit(1))()

print("Cached circuit retrieval:")
qc_bell1 = get_standard_circuit('bell')
qc_bell2 = get_standard_circuit('bell')  # From cache
print("  Retrieved circuits from cache")

# ============================================================================
# 3. CLOSURES
# ============================================================================
print("\n3. CLOSURES")
print("-" * 60)

def create_rotation_function(angle):
    """Closure: function that returns a function"""
    def apply_rotation(qc, qubit):
        qc.ry(angle, qubit)
        return qc
    return apply_rotation

# Create specific rotation functions
rotate_45 = create_rotation_function(np.pi/4)
rotate_90 = create_rotation_function(np.pi/2)

# Use closures
qc_closure = QuantumCircuit(2)
qc_closure = rotate_45(qc_closure, 0)
qc_closure = rotate_90(qc_closure, 1)

print("Circuit using closures:")
print(qc_closure)

# ============================================================================
# 4. HIGHER-ORDER FUNCTIONS
# ============================================================================
print("\n4. HIGHER-ORDER FUNCTIONS")
print("-" * 60)

def apply_function_to_qubits(qc, qubit_list, gate_function):
    """Higher-order: function takes another function"""
    for q in qubit_list:
        qc = gate_function(qc, q)
    return qc

# Define gate functions
def hadamard_func(qc, q):
    qc.h(q)
    return qc

def paulix_func(qc, q):
    qc.x(q)
    return qc

# Use higher-order function
qc_higher = QuantumCircuit(3)
qc_higher = apply_function_to_qubits(qc_higher, [0, 1], hadamard_func)
qc_higher = apply_function_to_qubits(qc_higher, [2], paulix_func)

print("Circuit from higher-order functions:")
print(qc_higher)

# ============================================================================
# 5. RETURN FUNCTION FROM FUNCTION
# ============================================================================
print("\n5. RETURNING FUNCTIONS")
print("-" * 60)

def create_parametrized_gate(gate_type, **kwargs):
    """Factory function that returns customized gate functions"""
    
    if gate_type == 'rotation':
        axis = kwargs.get('axis', 'y')
        def rotation_gate(qc, q, angle):
            if axis == 'x':
                qc.rx(angle, q)
            elif axis == 'y':
                qc.ry(angle, q)
            elif axis == 'z':
                qc.rz(angle, q)
            return qc
        return rotation_gate
    
    elif gate_type == 'pauli':
        pauli = kwargs.get('pauli', 'x')
        def pauli_gate(qc, q):
            if pauli == 'x':
                qc.x(q)
            elif pauli == 'y':
                qc.y(q)
            elif pauli == 'z':
                qc.z(q)
            return qc
        return pauli_gate

# Create gate generators
ry_gate = create_parametrized_gate('rotation', axis='y')
x_gate = create_parametrized_gate('pauli', pauli='x')

# Use generated gates
qc_factory = QuantumCircuit(2)
qc_factory = ry_gate(qc_factory, 0, np.pi/6)
qc_factory = x_gate(qc_factory, 1)

print("Circuit from factory functions:")
print(qc_factory)

# ============================================================================
# 6. GENERATORS AND YIELD
# ============================================================================
print("\n6. GENERATORS")
print("-" * 60)

def circuit_generator(n_qubits, n_layers):
    """Generate circuits with progressive depth"""
    for layer in range(n_layers):
        qc = QuantumCircuit(n_qubits)
        for _ in range(layer + 1):
            for q in range(n_qubits):
                qc.h(q)
        yield qc

print("Generating circuits with increasing depth:")
for i, circuit in enumerate(circuit_generator(2, 3)):
    info = circuit.count_ops()
    print(f"  Layer {i}: {circuit.depth()} depth, {circuit.size()} size")

# ============================================================================
# 7. CONTEXT MANAGERS
# ============================================================================
print("\n7. CONTEXT MANAGERS")
print("-" * 60)

class CircuitBuilder:
    """Context manager for building circuits"""
    
    def __init__(self, n_qubits):
        self.n_qubits = n_qubits
        self.qc = None
    
    def __enter__(self):
        self.qc = QuantumCircuit(self.n_qubits)
        print(f"  Entering circuit builder ({self.n_qubits} qubits)")
        return self.qc
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            print(f"  Circuit built: {self.qc.size()} gates")
        else:
            print(f"  Error: {exc_val}")
        return False

# Use context manager
print("Using context manager:")
with CircuitBuilder(3) as qc:
    qc.h([0, 1, 2])
    qc.cx(0, 1)
    qc.cx(1, 2)

# ============================================================================
# 8. PARTIAL FUNCTIONS
# ============================================================================
print("\n8. PARTIAL FUNCTIONS")
print("-" * 60)

from functools import partial

def build_circuit_with_params(n_qubits, gates, angles=None):
    """Build circuit with parameters"""
    qc = QuantumCircuit(n_qubits)
    for gate, q in gates:
        if gate == 'h':
            qc.h(q)
        elif gate == 'ry':
            angle = angles.get(q, np.pi/4) if angles else np.pi/4
            qc.ry(angle, q)
    return qc

# Create specialized functions using partial
build_2qubit = partial(build_circuit_with_params, 2)
build_with_ry = partial(build_circuit_with_params, angles={0: np.pi/3})

print("Using partial functions:")
qc_partial = build_2qubit([('h', 0), ('ry', 1)])
print(f"  Built 2-qubit circuit: {qc_partial.size()} gates")

# ============================================================================
# 9. FUNCTION COMPOSITION
# ============================================================================
print("\n9. FUNCTION COMPOSITION")
print("-" * 60)

def compose_functions(*functions):
    """Compose multiple functions"""
    def composed(x):
        for f in reversed(functions):
            x = f(x)
        return x
    return composed

# Define simple functions
add_hadamard = lambda qc: qc.h(0) or qc
add_entanglement = lambda qc: qc.cx(0, 1) or qc
add_measurement = lambda qc: qc.measure(range(qc.num_qubits), 
                                       range(qc.num_clbits)) or qc

# Compose them
build_standard = compose_functions(
    add_hadamard,
    add_entanglement,
    add_measurement
)

qc_composed = build_standard(QuantumCircuit(2, 2))
print("Composed circuit:")
print(qc_composed)

# ============================================================================
# 10. PRACTICAL: VQE-STYLE OPTIMIZATION
# ============================================================================
print("\n10. PRACTICAL: OPTIMIZATION WORKFLOW")
print("-" * 60)

def vqe_optimizer(ansatz_func, initial_params, n_iterations=5):
    """VQE-like optimization using functions"""
    
    def objective(params):
        """Objective function to minimize"""
        qc = ansatz_func(params)
        # Simulate (mock energy)
        return sum(params)  # Simplified
    
    current_params = initial_params
    best_energy = objective(current_params)
    
    print(f"Starting VQE optimization:")
    print(f"  Initial energy: {best_energy:.4f}")
    
    for iteration in range(n_iterations):
        # Simple gradient-free update
        new_params = current_params + 0.01
        new_energy = objective(new_params)
        
        if new_energy < best_energy:
            best_energy = new_energy
            current_params = new_params
        
        print(f"    Iteration {iteration+1}: energy={best_energy:.4f}")
    
    return current_params, best_energy

def simple_ansatz(params):
    """Simple parametrized ansatz"""
    qc = QuantumCircuit(2)
    qc.ry(params[0] if len(params) > 0 else 0, 0)
    qc.ry(params[1] if len(params) > 1 else 0, 1)
    return qc

# Run optimization
params, energy = vqe_optimizer(simple_ansatz, [0.1, 0.2], n_iterations=5)

print("\n" + "=" * 60)
print("END OF SECTION 8.2")
print("=" * 60)
