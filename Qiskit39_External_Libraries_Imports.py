"""
Section 7: Libraries & Reusability
File 39: Importing and Using External Libraries
Author: Qiskit Learning Path
Description: Working with Qiskit standard libraries and utilities.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.circuit import Parameter, QuantumCircuit as QC
from qiskit.primitives import Estimator, Sampler
import numpy as np

print("=" * 60)
print("SECTION 7.3: EXTERNAL LIBRARIES & IMPORTS")
print("=" * 60)

# ============================================================================
# 1. QISKIT IMPORTS
# ============================================================================
print("\n1. QISKIT CORE IMPORTS")
print("-" * 60)

print("Essential Qiskit imports:")
print("  from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister")
print("  from qiskit_aer import AerSimulator")
print("  from qiskit.visualization import plot_circuit, plot_histogram")
print("  from qiskit.circuit import Parameter")

# ============================================================================
# 2. CIRCUIT VISUALIZATION IMPORTS
# ============================================================================
print("\n2. VISUALIZATION IMPORTS")
print("-" * 60)

# Note: These require additional dependencies
print("Visualization libraries:")
print("  from qiskit.visualization import circuit_drawer")
print("  from qiskit.visualization import plot_histogram, plot_bloch_vector")
print("  from matplotlib import pyplot as plt")

# ============================================================================
# 3. NUMPY AND SCIPY INTEGRATION
# ============================================================================
print("\n3. NUMPY/SCIPY INTEGRATION")
print("-" * 60)

# Common numerical operations
angles = np.linspace(0, 2*np.pi, 5)
matrix = np.eye(2)
phases = np.exp(1j * angles)

print(f"Angles: {angles[:3]}")
print(f"Matrix shape: {matrix.shape}")
print(f"Phase factors: {phases[0]}")

# Use in circuits
qc_numpy = QuantumCircuit(1)
for angle in angles[:2]:
    qc_numpy.ry(angle, 0)

print("Circuit with numpy angles:")
print(qc_numpy)

# ============================================================================
# 4. PARAMETERIZED CIRCUITS
# ============================================================================
print("\n4. PARAMETERIZED CIRCUITS")
print("-" * 60)

# Define parameters
theta = Parameter('θ')
phi = Parameter('φ')
lambda_ = Parameter('λ')

# Create parameterized circuit
qc_param = QuantumCircuit(2, name='Parameterized')
qc_param.ry(theta, 0)
qc_param.ry(phi, 1)
qc_param.cx(0, 1)
qc_param.rz(lambda_, 0)

print(f"Parameterized circuit:\n{qc_param}")
print(f"Parameters: {qc_param.parameters}")

# Bind parameters
param_dict = {theta: np.pi/4, phi: np.pi/2, lambda_: np.pi/6}
qc_bound = qc_param.bind_parameters(param_dict)
print(f"\nBound circuit parameters")

# ============================================================================
# 5. PRE-BUILT CIRCUIT LIBRARY
# ============================================================================
print("\n5. CIRCUIT LIBRARY")
print("-" * 60)

# Standard circuit templates
from qiskit.circuit.library import (
    TwoLocal, 
    ZZFeatureMap, 
    RealAmplitudes,
    EfficientSU2
)

print("Available circuit templates:")
print("  TwoLocal: Two-local circuit for ansatz")
print("  ZZFeatureMap: Feature map with ZZ interactions")
print("  RealAmplitudes: Real-valued amplitude ansatz")
print("  EfficientSU2: Efficient SU(2) circuit")

# Example: Create a two-local circuit
try:
    tw_local = TwoLocal(3, 'ry', 'cz', entanglement='linear', reps=1)
    print(f"\nTwoLocal circuit created with {tw_local.num_parameters} parameters")
except:
    print("TwoLocal creation (requires full Qiskit installation)")

# ============================================================================
# 6. GATES LIBRARY
# ============================================================================
print("\n6. STANDARD GATES LIBRARY")
print("-" * 60)

from qiskit.circuit.library import (
    HGate,
    XGate,
    CXGate,
    CCXGate,
    SwapGate,
    iSwapGate
)

print("Available gate classes:")
print("  HGate, XGate, YGate, ZGate")
print("  CXGate, CZGate, CYGate")
print("  CCXGate (Toffoli)")
print("  SwapGate, iSwapGate")

# Use gate classes
qc_gates = QuantumCircuit(2)
h_gate = HGate()
cx_gate = CXGate()

qc_gates.append(h_gate, [0])
qc_gates.append(cx_gate, [0, 1])

print(f"\nCircuit using gate classes:\n{qc_gates}")

# ============================================================================
# 7. DECOMPOSITION AND TRANSPILATION
# ============================================================================
print("\n7. CIRCUIT TRANSPILATION")
print("-" * 60)

# Create a circuit with high-level gates
qc_abstract = QuantumCircuit(3)
qc_abstract.cx(0, 1)
qc_abstract.ccx(0, 1, 2)

print("Original circuit:")
print(qc_abstract)

# Decompose gates
qc_decomposed = qc_abstract.decompose()
print(f"\nDecomposed circuit (size: {qc_decomposed.size()})")

# ============================================================================
# 8. IMPORT SHORTCUTS
# ============================================================================
print("\n8. IMPORT SHORTCUTS & ALIASES")
print("-" * 60)

# Common aliases
from qiskit import IBMQ  # For quantum hardware access
from qiskit_aer import AerSimulator as Simulator

print("Common import aliases:")
print("  from qiskit_aer import AerSimulator as Simulator")
print("  from qiskit import IBMQ  # IBM Quantum access")
print("  from qiskit.utils import QuantumInstance")

# ============================================================================
# 9. CONDITIONAL IMPORTS
# ============================================================================
print("\n9. CONDITIONAL IMPORTS")
print("-" * 60)

def safe_import_visualization():
    """Safely import visualization tools"""
    try:
        from qiskit.visualization import circuit_drawer, plot_histogram
        print("Visualization tools imported successfully")
        return True
    except ImportError:
        print("Visualization tools not available (install qiskit[visualization])")
        return False

result = safe_import_visualization()

# ============================================================================
# 10. PRACTICAL: CREATING A LIBRARY
# ============================================================================
print("\n10. PRACTICAL: CREATING YOUR OWN LIBRARY")
print("-" * 60)

class QuantumLibrary:
    """Simple quantum circuit library"""
    
    def __init__(self, name):
        self.name = name
        self.circuits = {}
        self.parameters = {}
    
    def create_bell(self):
        """Create Bell state circuit"""
        qc = QuantumCircuit(2, name='Bell')
        qc.h(0)
        qc.cx(0, 1)
        return qc
    
    def create_grover_oracle(self, n_qubits):
        """Create simple Grover oracle"""
        qc = QuantumCircuit(n_qubits)
        for q in range(n_qubits):
            qc.z(q)
        return qc
    
    def create_qaoa_layer(self, n_qubits, beta):
        """Create QAOA layer"""
        qc = QuantumCircuit(n_qubits)
        for i in range(n_qubits-1):
            qc.rzz(2*beta, i, i+1)
        return qc
    
    def register_circuit(self, name, circuit):
        """Register a circuit"""
        self.circuits[name] = circuit
    
    def list_circuits(self):
        """List registered circuits"""
        return list(self.circuits.keys())

# Create and use library
lib = QuantumLibrary("MyQuantumLib")
lib.register_circuit("Bell", lib.create_bell())
lib.register_circuit("Oracle", lib.create_grover_oracle(2))

print(f"Library: {lib.name}")
print(f"Available circuits: {lib.list_circuits()}")

# Get a circuit
bell_from_lib = lib.circuits["Bell"]
print(f"\nBell state circuit from library:\n{bell_from_lib}")

print("\n" + "=" * 60)
print("END OF SECTION 7.3")
print("=" * 60)
