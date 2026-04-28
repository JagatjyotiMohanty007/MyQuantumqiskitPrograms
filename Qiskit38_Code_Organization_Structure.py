"""
Section 7: Libraries & Reusability
File 38: Code Organization and Project Structure
Author: Qiskit Learning Path
Description: Best practices for organizing quantum code projects.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
import numpy as np

print("=" * 60)
print("SECTION 7.2: CODE ORGANIZATION & PROJECT STRUCTURE")
print("=" * 60)

# ============================================================================
# 1. MODULE ORGANIZATION
# ============================================================================
print("\n1. MODULE ORGANIZATION")
print("-" * 60)

# Typical project structure:
structure = """
quantum_project/
├── circuits/
│   ├── __init__.py
│   ├── bell_states.py
│   ├── grover.py
│   └── vqe.py
├── utils/
│   ├── __init__.py
│   ├── simulators.py
│   └── visualization.py
├── tests/
│   ├── test_circuits.py
│   └── test_utils.py
├── main.py
└── README.md
"""

print("Recommended project structure:")
print(structure)

# ============================================================================
# 2. CIRCUIT LIBRARY EXAMPLE
# ============================================================================
print("\n2. CIRCUIT LIBRARY STRUCTURE")
print("-" * 60)

# Simulate circuits module
class BellStateCircuits:
    """Library of Bell state circuits"""
    
    @staticmethod
    def bell_00():
        """Create |Φ+⟩ = (|00⟩ + |11⟩)/√2"""
        qc = QuantumCircuit(2, name='Bell_00')
        qc.h(0)
        qc.cx(0, 1)
        return qc
    
    @staticmethod
    def bell_01():
        """Create |Φ-⟩ = (|00⟩ - |11⟩)/√2"""
        qc = QuantumCircuit(2, name='Bell_01')
        qc.h(0)
        qc.x(1)
        qc.cx(0, 1)
        return qc
    
    @staticmethod
    def bell_10():
        """Create |Ψ+⟩ = (|01⟩ + |10⟩)/√2"""
        qc = QuantumCircuit(2, name='Bell_10')
        qc.x(0)
        qc.h(0)
        qc.cx(0, 1)
        return qc
    
    @staticmethod
    def bell_11():
        """Create |Ψ-⟩ = (|01⟩ - |10⟩)/√2"""
        qc = QuantumCircuit(2, name='Bell_11')
        qc.x(0)
        qc.h(0)
        qc.x(1)
        qc.cx(0, 1)
        return qc

# Use library
print("Bell state circuits available:")
for state in ['00', '01', '10', '11']:
    bell_func = getattr(BellStateCircuits, f'bell_{state}')
    qc = bell_func()
    print(f"  {qc.name}")

# ============================================================================
# 3. UTILITY FUNCTIONS
# ============================================================================
print("\n3. UTILITY FUNCTIONS")
print("-" * 60)

class CircuitUtils:
    """Utility functions for circuit manipulation"""
    
    @staticmethod
    def circuit_info(qc):
        """Get circuit information"""
        return {
            'num_qubits': qc.num_qubits,
            'num_clbits': qc.num_clbits,
            'size': qc.size(),
            'depth': qc.depth(),
            'gates': qc.count_ops()
        }
    
    @staticmethod
    def expand_circuit(qc, factor=2):
        """Expand circuit by repeating"""
        expanded = QuantumCircuit(qc.num_qubits, qc.num_clbits)
        for _ in range(factor):
            expanded.append(qc, list(range(qc.num_qubits)))
        return expanded
    
    @staticmethod
    def optimize_consecutive_gates(qc):
        """Remove consecutive identical gates"""
        # Simplified - actual optimization more complex
        return qc

# Test utilities
qc_test = QuantumCircuit(2)
qc_test.h([0, 1])
qc_test.cx(0, 1)

info = CircuitUtils.circuit_info(qc_test)
print("Circuit information:")
for key, value in info.items():
    print(f"  {key}: {value}")

# ============================================================================
# 4. CONFIGURATION MANAGEMENT
# ============================================================================
print("\n4. CONFIGURATION MANAGEMENT")
print("-" * 60)

class Config:
    """Global configuration"""
    
    # Algorithm parameters
    NUM_QUBITS = 3
    NUM_LAYERS = 2
    LEARNING_RATE = 0.01
    MAX_EPOCHS = 10
    
    # Simulation parameters
    SHOTS = 1000
    SEED = 42
    
    # Display options
    VERBOSE = True
    PLOT_CIRCUITS = False
    
    @classmethod
    def get_all(cls):
        """Get all config values"""
        return {k: v for k, v in cls.__dict__.items() 
               if not k.startswith('_')}

print("Configuration values:")
config_dict = Config.get_all()
for key, value in list(config_dict.items())[:5]:
    print(f"  {key}: {value}")

# ============================================================================
# 5. CLASS-BASED ORGANIZATION
# ============================================================================
print("\n5. CLASS-BASED ORGANIZATION")
print("-" * 60)

class QuantumAlgorithm:
    """Base class for quantum algorithms"""
    
    def __init__(self, name, num_qubits):
        self.name = name
        self.num_qubits = num_qubits
        self.circuit = None
    
    def construct_circuit(self):
        """Construct the circuit"""
        raise NotImplementedError
    
    def run(self, shots=100):
        """Run the algorithm"""
        if self.circuit is None:
            self.construct_circuit()
        return self.circuit

class SimpleAlgorithm(QuantumAlgorithm):
    """Simple algorithm example"""
    
    def construct_circuit(self):
        self.circuit = QuantumCircuit(self.num_qubits)
        for q in range(self.num_qubits):
            self.circuit.h(q)
        return self.circuit

# Use class-based approach
algo = SimpleAlgorithm("Simple", 3)
circuit = algo.run()
print(f"Algorithm: {algo.name}")
print(f"Qubits: {algo.num_qubits}")

# ============================================================================
# 6. NAMESPACE AND IMPORTS
# ============================================================================
print("\n6. NAMESPACE MANAGEMENT")
print("-" * 60)

# Simulating module structure
class modules:
    class circuits:
        @staticmethod
        def bell():
            return QuantumCircuit(2, name='Bell')
        
        @staticmethod
        def ghz(n):
            qc = QuantumCircuit(n)
            qc.h(0)
            for i in range(n-1):
                qc.cx(i, i+1)
            return qc
    
    class simulators:
        @staticmethod
        def count_operations(qc):
            return qc.count_ops()

# Use namespaced modules
bell_circuit = modules.circuits.bell()
ghz_circuit = modules.circuits.ghz(3)

print(f"Created Bell circuit: {bell_circuit.name}")
print(f"Created GHZ circuit with {ghz_circuit.num_qubits} qubits")

# ============================================================================
# 7. DOCUMENTATION STANDARDS
# ============================================================================
print("\n7. DOCUMENTATION STANDARDS")
print("-" * 60)

def create_bell_state_documented(q1, q2):
    """
    Create an entangled Bell state.
    
    Args:
        q1 (int): First qubit index
        q2 (int): Second qubit index
    
    Returns:
        QuantumCircuit: Circuit creating Bell state |Φ+⟩ = (|00⟩ + |11⟩)/√2
    
    Examples:
        >>> qc = QuantumCircuit(2)
        >>> qc = create_bell_state_documented(0, 1)
        >>> qc.draw()
    """
    qc = QuantumCircuit(max(q1, q2) + 1)
    qc.h(q1)
    qc.cx(q1, q2)
    return qc

# Extract docstring
print("Function documentation:")
print(create_bell_state_documented.__doc__)

# ============================================================================
# 8. ERROR HANDLING AND VALIDATION
# ============================================================================
print("\n8. ERROR HANDLING & VALIDATION")
print("-" * 60)

class CircuitValidator:
    """Validate quantum circuits"""
    
    @staticmethod
    def validate_qubits(num_qubits):
        """Validate qubit count"""
        if num_qubits <= 0:
            raise ValueError("Number of qubits must be positive")
        if num_qubits > 100:
            raise ValueError("Too many qubits for demo")
        return True
    
    @staticmethod
    def validate_circuit(qc):
        """Validate circuit structure"""
        if not isinstance(qc, QuantumCircuit):
            raise TypeError("Must be a QuantumCircuit")
        if qc.num_qubits == 0:
            raise ValueError("Circuit must have qubits")
        return True

# Test validation
try:
    CircuitValidator.validate_qubits(5)
    print("Valid qubit count: 5")
except ValueError as e:
    print(f"Error: {e}")

try:
    CircuitValidator.validate_qubits(-1)
except ValueError as e:
    print(f"Error: {e}")

# ============================================================================
# 9. LOGGING AND MONITORING
# ============================================================================
print("\n9. LOGGING AND MONITORING")
print("-" * 60)

class Logger:
    """Simple logging system"""
    
    def __init__(self, name):
        self.name = name
        self.logs = []
    
    def info(self, message):
        self.logs.append(f"[INFO] {message}")
        if Config.VERBOSE:
            print(f"[INFO] {message}")
    
    def warning(self, message):
        self.logs.append(f"[WARNING] {message}")
        print(f"[WARNING] {message}")
    
    def error(self, message):
        self.logs.append(f"[ERROR] {message}")
        print(f"[ERROR] {message}")

# Use logger
logger = Logger("QuantumApp")
logger.info("Starting quantum algorithm")
logger.warning("Limited qubits available")

# ============================================================================
# 10. PRACTICAL EXAMPLE: ORGANIZED PROJECT
# ============================================================================
print("\n10. PRACTICAL: ORGANIZED PROJECT")
print("-" * 60)

class QuantumProject:
    """Professional-grade quantum project structure"""
    
    def __init__(self, name, config):
        self.name = name
        self.config = config
        self.logger = Logger(name)
        self.circuits = {}
    
    def add_circuit(self, name, circuit):
        """Add circuit to project"""
        self.logger.info(f"Adding circuit: {name}")
        self.circuits[name] = circuit
    
    def list_circuits(self):
        """List all circuits"""
        return list(self.circuits.keys())
    
    def get_circuit_stats(self):
        """Get statistics for all circuits"""
        stats = {}
        for name, qc in self.circuits.items():
            stats[name] = CircuitUtils.circuit_info(qc)
        return stats

# Create and use project
project = QuantumProject("MyQuantumApp", Config.get_all())

qc1 = QuantumCircuit(2)
qc1.h([0, 1])
project.add_circuit("test1", qc1)

project.add_circuit("test2", QuantumCircuit(3))

print(f"Project: {project.name}")
print(f"Circuits: {project.list_circuits()}")

print("\n" + "=" * 60)
print("END OF SECTION 7.2")
print("=" * 60)
