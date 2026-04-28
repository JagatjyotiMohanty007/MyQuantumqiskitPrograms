"""
Section 5: Conditional Logic
File 29: Classical Conditional Logic
Author: Qiskit Learningclea Path
Description: Using classical conditional statements with quantum circuits.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 5.1: CLASSICAL CONDITIONAL LOGIC")
print("=" * 60)

# ============================================================================
# 1. IF-ELSE WITH MEASUREMENT RESULTS
# ============================================================================
print("\n1. IF-ELSE CONDITIONAL STATEMENTS")
print("-" * 60)

# Create a simple quantum circuit and measure
qc = QuantumCircuit(1, 1)
qc.h(0)
qc.measure(0, 0)

# Simulate and get result
simulator = AerSimulator()
result = simulator.run(qc, shots=1).result()
counts = result.get_counts()

print("Quantum circuit with measurement:")
print(f"{qc}\n")

# Get measurement result
measurement_result = list(counts.keys())[0]
print(f"Measurement result: {measurement_result}")

# Classical if-else logic
if measurement_result == '0':
    print("Measured |0⟩ state")
else:
    print("Measured |1⟩ state")

# ============================================================================
# 2. CONDITIONAL GATE APPLICATION
# ============================================================================
print("\n2. CONDITIONAL GATE APPLICATION ON MEASUREMENT")
print("-" * 60)

# Apply different gates based on measurement
qc_cond = QuantumCircuit(2, 1)
qc_cond.h(0)
qc_cond.measure(0, 0)

# Get measurement result
result_cond = simulator.run(qc_cond, shots=1).result()
counts_cond = result_cond.get_counts()
meas = list(counts_cond.keys())[0]

# Conditional logic
if meas == '0':
    qc_cond.x(1)    # Apply X if measured 0
else:
    qc_cond.z(1)    # Apply Z if measured 1

print(f"Circuit with conditional gates:\n{qc_cond}")

# ============================================================================
# 3. CLASSICAL BIT CONDITIONS
# ============================================================================
print("\n3. CHECKING CLASSICAL BITS")
print("-" * 60)

qc_classbit = QuantumCircuit(2, 2)
qc_classbit.h(0)
qc_classbit.measure([0, 1], [0, 1])

result_class = simulator.run(qc_classbit, shots=1).result()
counts_class = result_class.get_counts()
meas_bits = list(counts_class.keys())[0]

print(f"Measurement bits: {meas_bits}")
bit0 = meas_bits[1]  # First qubit
bit1 = meas_bits[0]  # Second qubit

print(f"Bit 0: {bit0}, Bit 1: {bit1}")

if bit0 == '0' and bit1 == '0':
    print("Both qubits measured to |0⟩")
elif bit0 == '1' and bit1 == '1':
    print("Both qubits measured to |1⟩")
else:
    print("Mixed measurement results")

# ============================================================================
# 4. IF-ELIF-ELSE CHAINS
# ============================================================================
print("\n4. IF-ELIF-ELSE CHAINS")
print("-" * 60)

qc_chain = QuantumCircuit(2, 2)
qc_chain.h([0, 1])
qc_chain.measure([0, 1], [0, 1])

result_chain = simulator.run(qc_chain, shots=1).result()
counts_chain = result_chain.get_counts()
meas_chain = list(counts_chain.keys())[0]

print(f"Measurement result: {meas_chain}")

# Multiple conditions
if meas_chain == '00':
    print("Result 00: Ground state")
elif meas_chain == '01':
    print("Result 01: Mixed state 1")
elif meas_chain == '10':
    print("Result 10: Mixed state 2")
else:  # '11'
    print("Result 11: Excited state")

# ============================================================================
# 5. NESTED CONDITIONS
# ============================================================================
print("\n5. NESTED CONDITIONAL LOGIC")
print("-" * 60)

qc_nested = QuantumCircuit(2, 2)
qc_nested.h([0, 1])
qc_nested.measure([0, 1], [0, 1])

result_nested = simulator.run(qc_nested, shots=1).result()
counts_nested = result_nested.get_counts()
meas_nested = list(counts_nested.keys())[0]

# Nested if-else
if meas_nested[0] == '0':
    print("First qubit is |0⟩")
    if meas_nested[1] == '0':
        print("  Second qubit is also |0⟩")
    else:
        print("  Second qubit is |1⟩")
else:
    print("First qubit is |1⟩")
    if meas_nested[1] == '0':
        print("  Second qubit is |0⟩")
    else:
        print("  Second qubit is also |1⟩")

# ============================================================================
# 6. BUILDING CONDITIONAL CIRCUITS DYNAMICALLY
# ============================================================================
print("\n6. DYNAMIC CIRCUIT CONSTRUCTION")
print("-" * 60)

def build_circuit_based_on_measurement(measurement_value):
    """Build different circuits based on external condition"""
    qc = QuantumCircuit(1)
    
    if measurement_value == '0':
        qc.h(0)
    else:
        qc.x(0)
    
    return qc

# Build two different circuits
qc_case0 = build_circuit_based_on_measurement('0')
qc_case1 = build_circuit_based_on_measurement('1')

print("Circuit for measurement = '0':")
print(qc_case0)
print("\nCircuit for measurement = '1':")
print(qc_case1)

# ============================================================================
# 7. FEEDBACK-BASED CIRCUITS
# ============================================================================
print("\n7. FEEDBACK-BASED CIRCUIT FLOW")
print("-" * 60)

# This simulates a simple feedback loop
def quantum_feedback_loop():
    """Simulate a feedback-based quantum algorithm"""
    max_iterations = 3
    iteration = 0
    target_reached = False
    
    while iteration < max_iterations and not target_reached:
        qc = QuantumCircuit(1, 1)
        qc.h(0)
        qc.measure(0, 0)
        
        result = simulator.run(qc, shots=1).result()
        measurement = list(result.get_counts().keys())[0]
        
        print(f"Iteration {iteration}: Measurement = {measurement}")
        
        if measurement == '0':
            target_reached = True
            print("Target state reached!")
        
        iteration += 1
    
    if not target_reached:
        print("Maximum iterations reached without target")

quantum_feedback_loop()

# ============================================================================
# 8. BOOLEAN LOGIC OPERATIONS
# ============================================================================
print("\n8. BOOLEAN LOGIC ON MEASUREMENTS")
print("-" * 60)

qc_bool = QuantumCircuit(3, 3)
qc_bool.h([0, 1, 2])
qc_bool.measure([0, 1, 2], [0, 1, 2])

result_bool = simulator.run(qc_bool, shots=1).result()
counts_bool = result_bool.get_counts()
meas_bool = list(counts_bool.keys())[0]

b0, b1, b2 = meas_bool[2], meas_bool[1], meas_bool[0]

# Boolean operations
print(f"Qubits: {b0}, {b1}, {b2}")
print(f"AND: {b0} AND {b1} = {b0=='1' and b1=='1'}")
print(f"OR: {b0} OR {b1} = {b0=='1' or b1=='1'}")
print(f"NOT: NOT {b2} = {b2=='0'}")

# ============================================================================
# 9. CONDITION-BASED ERROR HANDLING
# ============================================================================
print("\n9. ERROR HANDLING WITH CONDITIONS")
print("-" * 60)

def validate_measurement(measurement):
    """Validate measurement result"""
    valid_results = {'0', '1', '00', '01', '10', '11'}
    
    if measurement in valid_results:
        return True
    else:
        return False

test_measurements = ['0', '1', '2', '00', '01', '11']

for meas in test_measurements:
    if validate_measurement(meas):
        print(f"{meas}: Valid measurement")
    else:
        print(f"{meas}: Invalid measurement")

# ============================================================================
# 10. PRACTICAL CONDITIONAL FLOW EXAMPLE
# ============================================================================
print("\n10. PRACTICAL EXAMPLE: ADAPTIVE CIRCUIT")
print("-" * 60)

def adaptive_quantum_circuit(quality_threshold=0.75):
    """Build circuit adaptively based on measured data"""
    qc = QuantumCircuit(2, 2)
    qc.h([0, 1])
    qc.measure([0, 1], [0, 1])
    
    # Simulate
    result = simulator.run(qc, shots=100).result()
    counts = result.get_counts()
    
    # Calculate quality
    max_count = max(counts.values())
    quality = max_count / 100
    
    print(f"Quality: {quality:.2f}")
    
    if quality >= quality_threshold:
        print("Quality threshold met!")
        return "Success"
    else:
        print("Quality threshold not met, retry needed")
        return "Retry"

status = adaptive_quantum_circuit()

print("\n" + "=" * 60)
print("END OF SECTION 5.1")
print("=" * 60)
