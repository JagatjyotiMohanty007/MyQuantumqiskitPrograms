"""
Section 9: 20 Quantum Gates
File 46: Custom Gates and Circuit Composition
Author: Qiskit Learning Path
Description: Creating custom gates and composing circuits.
"""

from qiskit import QuantumCircuit, QuantumRegister
from qiskit.circuit.library import HGate, XGate, CXGate
import numpy as np

print("=" * 60)
print("SECTION 9.4: CUSTOM GATES & COMPOSITION")
print("=" * 60)

# ============================================================================
# 1. DEFINING CUSTOM GATES
# ============================================================================
print("\n1. CUSTOM GATE DEFINITION")
print("-" * 60)

def my_custom_gate():
    """Define a custom two-qubit gate"""
    qc = QuantumCircuit(2, name='MyGate')
    qc.h(0)
    qc.cx(0, 1)
    qc.z(1)
    return qc

# Use the custom gate
custom_qc = QuantumCircuit(3)
my_gate = my_custom_gate()
custom_qc.append(my_gate, [0, 1])
custom_qc.h(2)

print("Custom gate created and used:")
print(custom_qc)

# ============================================================================
# 2. GATE WITH PARAMETERS
# ============================================================================
print("\n2. PARAMETRIC CUSTOM GATES")
print("-" * 60)

def parametric_gate(angle, axis='y'):
    """Custom gate with parameters"""
    qc = QuantumCircuit(1, name=f'Param_{axis}')
    
    if axis == 'x':
        qc.rx(angle, 0)
    elif axis == 'y':
        qc.ry(angle, 0)
    elif axis == 'z':
        qc.rz(angle, 0)
    
    return qc

# Use parametric gate
pg = parametric_gate(np.pi/4, 'y')
print(f"Parametric gate with angle π/4:")
print(pg)

# ============================================================================
# 3. MULTI-QUBIT CUSTOM GATES
# ============================================================================
print("\n3. MULTI-QUBIT CUSTOM GATES")
print("-" * 60)

def entangle_and_measure():
    """Custom multi-qubit gate"""
    qc = QuantumCircuit(3, 3, name='Entangle_Measure')
    qc.h(0)
    qc.cx(0, 1)
    qc.cx(1, 2)
    qc.measure([0, 1, 2], [0, 1, 2])
    return qc

em = entangle_and_measure()
print("Multi-qubit custom gate:")
print(em)

# ============================================================================
# 4. GATE AS QUANTUM CIRCUIT METHOD
# ============================================================================
print("\n4. EXTENDING QUANTUMCIRCUIT")
print("-" * 60)

class MyQuantumCircuit(QuantumCircuit):
    """Extended QuantumCircuit with custom methods"""
    
    def my_bell_state(self, q1, q2):
        """Add Bell state creation"""
        self.h(q1)
        self.cx(q1, q2)
        return self
    
    def my_ghz(self, qubits):
        """Add GHZ state creation"""
        self.h(qubits[0])
        for q in qubits[1:]:
            self.cx(qubits[0], q)
        return self

# Use extended circuit
ext_qc = MyQuantumCircuit(3)
ext_qc.my_ghz([0, 1, 2])

print("Extended QuantumCircuit with custom methods:")
print(ext_qc)

# ============================================================================
# 5. GATE LIBRARY ORGANIZATION
# ============================================================================
print("\n5. GATE LIBRARY ORGANIZATION")
print("-" * 60)

class GateLibrary:
    """Organization of custom gates"""
    
    @staticmethod
    def bell_state(variant=0):
        """Bell state variants"""
        qc = QuantumCircuit(2, name=f'Bell_{variant}')
        qc.h(0)
        qc.cx(0, 1)
        if variant > 0:
            qc.x(variant - 1)
        return qc
    
    @staticmethod
    def w_state(n):
        """W state (one qubit in |1⟩)"""
        qc = QuantumCircuit(n, name='W_state')
        # Simplified W state
        for i in range(n):
            qc.x(i)
        return qc
    
    @staticmethod
    def superposition(n):
        """Equal superposition"""
        qc = QuantumCircuit(n, name='Superposition')
        for q in range(n):
            qc.h(q)
        return qc

# Use library
print("Gate library access:")
bell = GateLibrary.bell_state(0)
print(f"  Bell state: {bell.size()} gates")

super_pos = GateLibrary.superposition(3)
print(f"  3-qubit superposition: {super_pos.size()} gates")

# ============================================================================
# 6. GATE COMPOSITION AND NESTING
# ============================================================================
print("\n6. GATE COMPOSITION")
print("-" * 60)

# Level 1: Basic gates
def level1_gate():
    qc = QuantumCircuit(1)
    qc.h(0)
    return qc

# Level 2: Composite from Level 1
def level2_gate():
    qc = QuantumCircuit(2)
    l1 = level1_gate()
    qc.append(l1, [0])
    qc.append(l1, [1])
    qc.cx(0, 1)
    return qc

# Level 3: Composite from Level 2
def level3_circuit():
    qc = QuantumCircuit(4)
    l2 = level2_gate()
    qc.append(l2, [0, 1])
    qc.append(l2, [2, 3])
    return qc

l3 = level3_circuit()
print("Hierarchical gate composition:")
print(f"  Level 3 circuit: {l3.size()} operations, {l3.depth()} depth")

# ============================================================================
# 7. CONDITIONAL GATE APPLICATION
# ============================================================================
print("\n7. CONDITIONAL GATE CREATION")
print("-" * 60)

def conditional_gate(apply_entanglement=True, apply_phase=True):
    """Gate with conditional components"""
    qc = QuantumCircuit(2)
    
    qc.h([0, 1])
    
    if apply_entanglement:
        qc.cx(0, 1)
    
    if apply_phase:
        qc.s([0, 1])
    
    return qc

# Create variations
simple = conditional_gate(False, False)
entangled = conditional_gate(True, False)
complete = conditional_gate(True, True)

print("Conditional gate variations:")
print(f"  Simple: {simple.size()} gates")
print(f"  Entangled: {entangled.size()} gates")
print(f"  Complete: {complete.size()} gates")

# ============================================================================
# 8. GATE WITH SIDE EFFECTS
# ============================================================================
print("\n8. GATES WITH LOGGING")
print("-" * 60)

class LoggedGate:
    """Gate that logs its operations"""
    
    def __init__(self):
        self.log = []
    
    def create_circuit(self):
        qc = QuantumCircuit(2)
        self.log.append("Created 2-qubit circuit")
        
        qc.h(0)
        self.log.append("Added H to qubit 0")
        
        qc.cx(0, 1)
        self.log.append("Added CX(0->1)")
        
        return qc
    
    def get_log(self):
        return self.log

lg = LoggedGate()
qc = lg.create_circuit()
print("Logged operations:")
for entry in lg.get_log():
    print(f"  {entry}")

# ============================================================================
# 9. CIRCUIT TEMPLATES
# ============================================================================
print("\n9. CIRCUIT TEMPLATES")
print("-" * 60)

class CircuitTemplate:
    """Template for common circuit patterns"""
    
    @staticmethod
    def variational_ansatz(n_qubits, n_layers, params=None):
        """VQE-style ansatz"""
        qc = QuantumCircuit(n_qubits)
        
        if params is None:
            params = [0.1] * (2 * n_layers * n_qubits)
        
        for layer in range(n_layers):
            for q in range(n_qubits):
                idx = layer * n_qubits + q
                if idx < len(params):
                    qc.ry(params[idx], q)
            for q in range(n_qubits - 1):
                qc.cx(q, q+1)
        
        return qc
    
    @staticmethod
    def qaoa_mixer(n_qubits, beta):
        """QAOA mixer"""
        qc = QuantumCircuit(n_qubits)
        for q in range(n_qubits):
            qc.rx(2*beta, q)
        return qc

v_ans = CircuitTemplate.variational_ansatz(3, 2)
print(f"Variational ansatz: {v_ans.size()} gates")

mixer = CircuitTemplate.qaoa_mixer(3, np.pi/4)
print(f"QAOA mixer: {mixer.size()} gates")

# ============================================================================
# 10. PRACTICAL: COMPLETE CUSTOM GATE SYSTEM
# ============================================================================
print("\n10. PRACTICAL: COMPLETE CUSTOM GATE SYSTEM")
print("-" * 60)

class AdvancedGateLibrary:
    """Complete custom gate system"""
    
    def __init__(self):
        self.gates = {}
        self.register_defaults()
    
    def register_defaults(self):
        """Register commonly used gates"""
        self.register('bell', lambda: QuantumCircuit(2))
        self.register('ghz', lambda n: QuantumCircuit(n))
    
    def register(self, name, gate_func):
        """Register a custom gate"""
        self.gates[name] = gate_func
    
    def create(self, name, *args):
        """Create registered gate"""
        if name in self.gates:
            return self.gates[name](*args)
        else:
            raise ValueError(f"Gate {name} not found")
    
    def list_gates(self):
        """List available gates"""
        return list(self.gates.keys())

# Use advanced library
lib = AdvancedGateLibrary()
print(f"Registered gates: {lib.list_gates()}")

bell_qc = lib.create('bell')
print(f"Created Bell state circuit")

print("\n" + "=" * 60)
print("END OF SECTION 9.4")
print("=" * 60)
