"""
Section 8: Functions & Programming
File 42: Debugging and Testing Functions
Author: Qiskit Learning Path
Description: Debugging, testing, and validating quantum functions.
"""

from qiskit import QuantumCircuit, QuantumRegister
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 8.3: DEBUGGING & TESTING")
print("=" * 60)

# ============================================================================
# 1. PRINT DEBUGGING
# ============================================================================
print("\n1. PRINT-BASED DEBUGGING")
print("-" * 60)

def debug_circuit_creation(n_qubits, layers):
    """Function with debug prints"""
    print(f"  [DEBUG] Creating circuit: {n_qubits} qubits, {layers} layers")
    
    qc = QuantumCircuit(n_qubits)
    for layer in range(layers):
        print(f"  [DEBUG] Adding layer {layer}")
        for q in range(n_qubits):
            qc.h(q)
        for q in range(n_qubits - 1):
            qc.cx(q, q+1)
    
    print(f"  [DEBUG] Final circuit: {qc.size()} operations")
    return qc

qc_debug = debug_circuit_creation(2, 2)

# ============================================================================
# 2. ASSERTIONS
# ============================================================================
print("\n2. ASSERTIONS FOR VALIDATION")
print("-" * 60)

def safe_circuit_creation(n_qubits):
    """Function with assertions"""
    assert n_qubits > 0, "Number of qubits must be positive"
    assert n_qubits <= 100, "Too many qubits"
    
    qc = QuantumCircuit(n_qubits)
    assert qc.num_qubits == n_qubits, "Qubits mismatch"
    
    qc.h(range(n_qubits))
    return qc

try:
    qc_safe = safe_circuit_creation(5)
    print(f"Valid circuit created: {qc_safe.num_qubits} qubits")
except AssertionError as e:
    print(f"Assertion failed: {e}")

try:
    qc_invalid = safe_circuit_creation(-1)
except AssertionError as e:
    print(f"Expected error: {e}")

# ============================================================================
# 3. EXCEPTION HANDLING
# ============================================================================
print("\n3. EXCEPTION HANDLING")
print("-" * 60)

def robust_gate_application(qc, gate_type, qubit, *args):
    """Robust function with error handling"""
    try:
        if gate_type == 'h':
            qc.h(qubit)
        elif gate_type == 'rx':
            angle = args[0] if args else np.pi/2
            qc.rx(angle, qubit)
        elif gate_type == 'cx':
            target = args[0] if args else 0
            qc.cx(qubit, target)
        else:
            raise ValueError(f"Unknown gate: {gate_type}")
        
        return qc
    except ValueError as e:
        print(f"  Error: {e}")
        return None
    except Exception as e:
        print(f"  Unexpected error: {e}")
        return None

qc_robust = QuantumCircuit(2)
robust_gate_application(qc_robust, 'h', 0)
robust_gate_application(qc_robust, 'invalid', 0)

# ============================================================================
# 4. UNIT TESTS
# ============================================================================
print("\n4. UNIT TESTS")
print("-" * 60)

def test_circuit_properties():
    """Test circuit properties"""
    tests_passed = 0
    tests_failed = 0
    
    # Test 1: Circuit size
    qc = QuantumCircuit(3)
    qc.h([0, 1, 2])
    
    if qc.size() == 3:
        print("  ✓ Test 1 passed: Circuit size correct")
        tests_passed += 1
    else:
        print(f"  ✗ Test 1 failed: Expected size 3, got {qc.size()}")
        tests_failed += 1
    
    # Test 2: Gate count
    qc2 = QuantumCircuit(2)
    qc2.h([0, 1])
    qc2.cx(0, 1)
    
    gates = qc2.count_ops()
    if gates['h'] == 2 and gates['cx'] == 1:
        print("  ✓ Test 2 passed: Gate counts correct")
        tests_passed += 1
    else:
        print(f"  ✗ Test 2 failed: Unexpected gate counts")
        tests_failed += 1
    
    # Test 3: Measurement capability
    qc3 = QuantumCircuit(1, 1)
    qc3.h(0)
    qc3.measure(0, 0)
    
    if qc3.num_clbits == 1:
        print("  ✓ Test 3 passed: Measurement setup correct")
        tests_passed += 1
    else:
        print("  ✗ Test 3 failed: Measurement issue")
        tests_failed += 1
    
    return tests_passed, tests_failed

passed, failed = test_circuit_properties()
print(f"\nTests: {passed} passed, {failed} failed")

# ============================================================================
# 5. LOGGING FUNCTION STATUS
# ============================================================================
print("\n5. FUNCTION STATUS LOGGING")
print("-" * 60)

def logged_circuit_builder(n_layers, log_file=None):
    """Build circuit with logging"""
    log_messages = []
    
    qc = QuantumCircuit(3)
    log_messages.append(f"Created circuit with {qc.num_qubits} qubits")
    
    for layer in range(n_layers):
        qc.h(range(3))
        log_messages.append(f"Layer {layer}: Added Hadamard gates")
        
        qc.cx(0, 1)
        qc.cx(1, 2)
        log_messages.append(f"Layer {layer}: Added entanglement")
    
    for msg in log_messages:
        print(f"  [LOG] {msg}")
    
    return qc, log_messages

circuit, logs = logged_circuit_builder(2)

# ============================================================================
# 6. SANITY CHECKS
# ============================================================================
print("\n6. SANITY CHECKS")
print("-" * 60)

def sanity_check_circuit(qc):
    """Perform sanity checks on circuit"""
    checks = {}
    
    # Check 1: Non-empty
    checks['non_empty'] = qc.size() > 0
    
    # Check 2: Reasonable size
    checks['reasonable_size'] = qc.size() < 1000
    
    # Check 3: Depth vs size
    checks['depth_vs_size'] = qc.depth() <= qc.size()
    
    # Check 4: Valid qubit count
    checks['valid_qubits'] = 0 < qc.num_qubits <= 100
    
    # Print results
    print("  Sanity checks:")
    for check_name, result in checks.items():
        status = "✓" if result else "✗"
        print(f"    {status} {check_name}: {result}")
    
    return all(checks.values())

qc_check = QuantumCircuit(3)
qc_check.h([0, 1, 2])
qc_check.cx(0, 1)
all_ok = sanity_check_circuit(qc_check)

# ============================================================================
# 7. SIMULATION-BASED TESTING
# ============================================================================
print("\n7. SIMULATION-BASED TESTING")
print("-" * 60)

def test_measurement_distribution():
    """Test that measurement gives expected distribution"""
    simulator = AerSimulator()
    
    # Test 1: All |0⟩ state
    qc = QuantumCircuit(1, 1)
    qc.measure(0, 0)
    
    result = simulator.run(qc, shots=100).result()
    counts = result.get_counts()
    
    if '0' in counts and counts['0'] == 100:
        print("  ✓ Test 1: |0⟩ state measured correctly")
    else:
        print(f"  ✗ Test 1: Unexpected results: {counts}")
    
    # Test 2: Superposition (should be ~50/50)
    qc2 = QuantumCircuit(1, 1)
    qc2.h(0)
    qc2.measure(0, 0)
    
    result2 = simulator.run(qc2, shots=1000).result()
    counts2 = result2.get_counts()
    
    prob_0 = counts2.get('0', 0) / 1000
    prob_1 = counts2.get('1', 0) / 1000
    
    if 0.4 < prob_0 < 0.6 and 0.4 < prob_1 < 0.6:
        print(f"  ✓ Test 2: Superposition ~50/50 ({prob_0:.1%}/{prob_1:.1%})")
    else:
        print(f"  ✗ Test 2: Unexpected distribution")

test_measurement_distribution()

# ============================================================================
# 8. EDGE CASE TESTING
# ============================================================================
print("\n8. EDGE CASE TESTING")
print("-" * 60)

def test_edge_cases():
    """Test edge cases"""
    print("  Testing edge cases:")
    
    # Single qubit
    qc1 = QuantumCircuit(1)
    qc1.h(0)
    print(f"    ✓ Single qubit circuit: {qc1.size()} operations")
    
    # Many qubits (reasonable limit)
    qc2 = QuantumCircuit(10)
    qc2.h(range(10))
    print(f"    ✓ 10-qubit circuit: {qc2.num_qubits} qubits")
    
    # Empty circuit (no gates)
    qc3 = QuantumCircuit(2)
    if qc3.size() == 0:
        print(f"    ✓ Empty circuit: size={qc3.size()}")
    
    # Parameterized gates
    from qiskit.circuit import Parameter
    theta = Parameter('θ')
    qc4 = QuantumCircuit(1)
    qc4.ry(theta, 0)
    print(f"    ✓ Parameterized circuit: {len(qc4.parameters)} parameters")

test_edge_cases()

# ============================================================================
# 10. PRACTICAL: TEST SUITE
# ============================================================================
print("\n10. PRACTICAL: COMPLETE TEST SUITE")
print("-" * 60)

class CircuitTestSuite:
    """Complete test suite for circuits"""
    
    def __init__(self):
        self.passed = 0
        self.failed = 0
    
    def test_creation(self):
        """Test circuit creation"""
        try:
            qc = QuantumCircuit(3)
            assert qc.num_qubits == 3
            self.passed += 1
            print("  ✓ Creation test passed")
        except Exception as e:
            self.failed += 1
            print(f"  ✗ Creation test failed: {e}")
    
    def test_gates(self):
        """Test gate operations"""
        try:
            qc = QuantumCircuit(2)
            qc.h(0)
            qc.cx(0, 1)
            assert qc.size() == 2
            self.passed += 1
            print("  ✓ Gates test passed")
        except Exception as e:
            self.failed += 1
            print(f"  ✗ Gates test failed: {e}")
    
    def test_measurement(self):
        """Test measurement"""
        try:
            qc = QuantumCircuit(1, 1)
            qc.measure(0, 0)
            assert qc.num_clbits == 1
            self.passed += 1
            print("  ✓ Measurement test passed")
        except Exception as e:
            self.failed += 1
            print(f"  ✗ Measurement test failed: {e}")
    
    def run_all(self):
        """Run all tests"""
        print("Running test suite:")
        self.test_creation()
        self.test_gates()
        self.test_measurement()
        print(f"\nResults: {self.passed} passed, {self.failed} failed")

suite = CircuitTestSuite()
suite.run_all()

print("\n" + "=" * 60)
print("END OF SECTION 8.3")
print("=" * 60)
