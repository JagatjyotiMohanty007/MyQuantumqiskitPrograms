"""
Section 7: Libraries & Reusability
File 37: Creating Reusable Gate Modules
Author: Qiskit Learning Path
Description: Creating modular, reusable quantum gate functions and patterns.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 7.1: CREATING REUSABLE MODULES")
print("=" * 60)

# ============================================================================
# 1. SIMPLE GATE FUNCTIONS
# ============================================================================
print("\n1. REUSABLE GATE FUNCTIONS")
print("-" * 60)

def apply_hadamard_to_all(qc, num_qubits):
    """Apply Hadamard to all qubits"""
    for i in range(num_qubits):
        qc.h(i)
    return qc

def apply_pauli_x_to_odd(qc, num_qubits):
    """Apply X gate to odd-indexed qubits"""
    for i in range(1, num_qubits, 2):
        qc.x(i)
    return qc

# Test functions
qc1 = QuantumCircuit(3)
qc1 = apply_hadamard_to_all(qc1, 3)
print("Circuit with Hadamard to all:")
print(qc1)

qc2 = QuantumCircuit(4)
qc2 = apply_pauli_x_to_odd(qc2, 4)
print("\nCircuit with X on odd qubits:")
print(qc2)

# ============================================================================
# 2. PARAMETERIZED GATE MODULES
# ============================================================================
print("\n2. PARAMETERIZED GATE MODULES")
print("-" * 60)

def rotation_layer(qc, angles, axis='y'):
    """Apply rotation layer with given angles"""
    for i, angle in enumerate(angles):
        if axis == 'x':
            qc.rx(angle, i)
        elif axis == 'y':
            qc.ry(angle, i)
        elif axis == 'z':
            qc.rz(angle, i)
    return qc

def entanglement_layer(qc, num_qubits):
    """Apply nearest-neighbor entanglement"""
    for i in range(num_qubits - 1):
        qc.cx(i, i+1)
    return qc

# Test
angles = [np.pi/4, np.pi/6, np.pi/3]
qc_param = QuantumCircuit(3)
qc_param = rotation_layer(qc_param, angles, 'y')
qc_param = entanglement_layer(qc_param, 3)

print("Parameterized layered circuit:")
print(qc_param)

# ============================================================================
# 3. SUBCIRCUIT COMPOSITION
# ============================================================================
print("\n3. SUBCIRCUIT COMPOSITION")
print("-" * 60)

def bell_state():
    """Create Bell state"""
    qc = QuantumCircuit(2, name='Bell')
    qc.h(0)
    qc.cx(0, 1)
    return qc

def swap_test():
    """Create SWAP test circuit"""
    qc = QuantumCircuit(3, name='SwapTest')
    qc.h(2)
    qc.cswap(2, 0, 1)
    qc.h(2)
    return qc

# Compose circuits
main_circuit = QuantumCircuit(3)
bell = bell_state()
main_circuit.append(bell, [0, 1])
main_circuit.append(swap_test()[0:3], [0, 1, 2])

print("Composed circuit:")
print(main_circuit)

# ============================================================================
# 4. CLASS-BASED GATE TEMPLATES
# ============================================================================
print("\n4. CLASS-BASED TEMPLATES")
print("-" * 60)

class QuantumGateTemplate:
    """Template for creating reusable quantum gates"""
    
    def __init__(self, name, num_qubits):
        self.name = name
        self.num_qubits = num_qubits
    
    def create_circuit(self):
        """Subclasses override this"""
        return QuantumCircuit(self.num_qubits, name=self.name)

class XYInteractionGate(QuantumGateTemplate):
    """XY interaction gate"""
    
    def __init__(self, angle):
        super().__init__("XY", 2)
        self.angle = angle
    
    def create_circuit(self):
        qc = super().create_circuit()
        qc.rxx(self.angle, 0, 1)
        qc.ryy(self.angle, 0, 1)
        return qc

class PhaseGate(QuantumGateTemplate):
    """Phase correction gate"""
    
    def __init__(self, phase):
        super().__init__("Phase", 1)
        self.phase = phase
    
    def create_circuit(self):
        qc = super().create_circuit()
        qc.rz(self.phase, 0)
        return qc

# Use templates
xy_gate = XYInteractionGate(np.pi/4)
phase_gate = PhaseGate(np.pi/2)

print("XY gate circuit:")
print(xy_gate.create_circuit())

print("\nPhase gate circuit:")
print(phase_gate.create_circuit())

# ============================================================================
# 5. LIBRARY OF COMMON PATTERNS
# ============================================================================
print("\n5. COMMON PATTERN LIBRARY")
print("-" * 60)

class QuantumPatterns:
    """Library of common quantum patterns"""
    
    @staticmethod
    def create_ghz_state(n_qubits):
        """Create n-qubit GHZ state"""
        qc = QuantumCircuit(n_qubits, name=f'GHZ_{n_qubits}')
        qc.h(0)
        for i in range(n_qubits - 1):
            qc.cx(0, i+1)
        return qc
    
    @staticmethod
    def create_superposition(n_qubits):
        """Create equal superposition"""
        qc = QuantumCircuit(n_qubits, name=f'Superposition_{n_qubits}')
        for q in range(n_qubits):
            qc.h(q)
        return qc
    
    @staticmethod
    def create_phase_oracle(marked_states_bin, n_qubits):
        """Create a simple phase oracle"""
        qc = QuantumCircuit(n_qubits, name='Oracle')
        # Mark states with phase flip
        for state_bin in marked_states_bin:
            # This is simplified
            for i, bit in enumerate(state_bin):
                if bit == '0':
                    qc.x(i)
            qc.z(list(range(n_qubits)))  # Multi-controlled Z
            for i, bit in enumerate(state_bin):
                if bit == '0':
                    qc.x(i)
        return qc

# Test patterns
ghz = QuantumPatterns.create_ghz_state(3)
super_pos = QuantumPatterns.create_superposition(2)

print("GHZ state circuit:")
print(ghz)

print("\nSuperposition circuit:")
print(super_pos)

# ============================================================================
# 6. FUNCTION LIBRARY WITH MEASUREMENTS
# ============================================================================
print("\n6. MEASUREMENT FUNCTION LIBRARY")
print("-" * 60)

def prepare_and_measure(state_prep_func, n_qubits, n_shots=100):
    """Generic function to prepare state and measure"""
    qc = QuantumCircuit(n_qubits, n_qubits)
    
    # Apply state preparation
    qc = state_prep_func(qc)
    
    # Measure
    qc.measure(range(n_qubits), range(n_qubits))
    
    # Simulate
    simulator = AerSimulator()
    result = simulator.run(qc, shots=n_shots).result()
    return result.get_counts()

def prepare_equal_superposition(qc):
    """Prepare equal superposition"""
    for q in range(qc.num_qubits):
        qc.h(q)
    return qc

# Test measurement function
counts = prepare_and_measure(prepare_equal_superposition, 2, n_shots=100)
print("Measurement counts (equal superposition):")
print(counts)

# ============================================================================
# 7. DECORATOR PATTERN FOR GATES
# ============================================================================
print("\n7. DECORATOR PATTERN")
print("-" * 60)

def with_measurement(gate_func):
    """Decorator to add measurement to gate"""
    def wrapper(qc, *args, **kwargs):
        qc = gate_func(qc, *args, **kwargs)
        # Add measurement
        for i in range(qc.num_qubits):
            qc.measure(i, i)
        return qc
    return wrapper

@with_measurement
def simple_circuit(qc):
    for q in range(qc.num_qubits):
        qc.h(q)
    return qc

# Use decorated function
qc_decorated = QuantumCircuit(2, 2)
qc_decorated = simple_circuit(qc_decorated)
print("Decorated circuit with automatic measurement:")
print(qc_decorated)

# ============================================================================
# 8. CONFIGURATION-BASED CIRCUITS
# ============================================================================
print("\n8. CONFIGURATION-BASED CIRCUITS")
print("-" * 60)

class CircuitBuilder:
    """Build circuits from configuration"""
    
    def __init__(self, config):
        self.config = config
    
    def build(self):
        qc = QuantumCircuit(self.config['num_qubits'])
        
        # Apply gates from config
        for gate_spec in self.config['gates']:
            gate_type = gate_spec['type']
            qubits = gate_spec['qubits']
            
            if gate_type == 'H':
                for q in qubits:
                    qc.h(q)
            elif gate_type == 'X':
                for q in qubits:
                    qc.x(q)
            elif gate_type == 'CX':
                qc.cx(qubits[0], qubits[1])
        
        return qc

# Configuration
config = {
    'num_qubits': 3,
    'gates': [
        {'type': 'H', 'qubits': [0, 1]},
        {'type': 'CX', 'qubits': [0, 2]},
        {'type': 'X', 'qubits': [1]}
    ]
}

builder = CircuitBuilder(config)
qc_config = builder.build()
print("Circuit from configuration:")
print(qc_config)

# ============================================================================
# 9. GATE REGISTRY SYSTEM
# ============================================================================
print("\n9. GATE REGISTRY SYSTEM")
print("-" * 60)

class GateRegistry:
    """Registry for managing quantum gates"""
    
    def __init__(self):
        self.gates = {}
    
    def register(self, name, gate_func):
        """Register a gate function"""
        self.gates[name] = gate_func
    
    def get(self, name):
        """Retrieve a registered gate"""
        return self.gates.get(name)
    
    def list_gates(self):
        """List all registered gates"""
        return list(self.gates.keys())

# Create and use registry
registry = GateRegistry()

def hadamard_single(qc, qubit):
    qc.h(qubit)
    return qc

def pauli_x_single(qc, qubit):
    qc.x(qubit)
    return qc

registry.register('H', hadamard_single)
registry.register('X', pauli_x_single)

print("Registered gates:", registry.list_gates())

# ============================================================================
# 10. PRACTICAL EXAMPLE: COMPLETE MODULE
# ============================================================================
print("\n10. PRACTICAL: COMPLETE REUSABLE MODULE")
print("-" * 60)

class QuantumAlgorithmModule:
    """Complete module for quantum algorithm"""
    
    def __init__(self, n_qubits):
        self.n_qubits = n_qubits
    
    def prepare_initial_state(self):
        """Prepare initial state"""
        qc = QuantumCircuit(self.n_qubits)
        for q in range(self.n_qubits):
            qc.h(q)
        return qc
    
    def apply_oracle(self, qc, oracle_qubits):
        """Apply identity oracle"""
        # Simplified oracle
        for q in oracle_qubits:
            qc.z(q)
        return qc
    
    def diffusion_operator(self, qc):
        """Apply diffusion operator"""
        for q in range(self.n_qubits):
            qc.h(q)
        for q in range(self.n_qubits):
            qc.x(q)
        # Multi-controlled Z
        qc.h(self.n_qubits - 1)
        for q in range(self.n_qubits):
            qc.x(q)
        return qc
    
    def full_algorithm(self):
        """Run complete algorithm"""
        qc = self.prepare_initial_state()
        qc = self.apply_oracle(qc, range(self.n_qubits))
        qc = self.diffusion_operator(qc)
        return qc

# Use module
algorithm = QuantumAlgorithmModule(2)
qc_algo = algorithm.full_algorithm()
print("Complete algorithm module circuit:")
print(qc_algo)

print("\n" + "=" * 60)
print("END OF SECTION 7.1")
print("=" * 60)
