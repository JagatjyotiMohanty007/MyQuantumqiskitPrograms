"""
Section 5: Conditional Logic
File 32: Error Correction with Conditional Logic
Author: Qiskit Learning Path
Description: Basic error detection and conditional correction strategies.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 5.4: ERROR CORRECTION WITH CONDITIONAL LOGIC")
print("=" * 60)

# ============================================================================
# 1. BASIC ERROR DETECTION
# ============================================================================
print("\n1. BASIC ERROR DETECTION")
print("-" * 60)

# Simple parity check
qc_parity = QuantumCircuit(3, 2)

# Encode: qubits 0,1 contain data, qubit 2 is parity
qc_parity.x(0)  # Set qubit 0 to |1⟩
# Qubit 1 is |0⟩
# Calculate parity: 1 XOR 0 = 1
qc_parity.cx(0, 2)  # Copy qubit 0 to parity
qc_parity.cx(1, 2)  # XOR qubit 1 into parity

# Measure parity
qc_parity.measure([0, 1], [0, 1])

print("Parity check circuit for error detection:")
print(f"{qc_parity}")

# ============================================================================
# 2. CONDITIONAL CORRECTION
# ============================================================================
print("\n2. CONDITIONAL CORRECTION")
print("-" * 60)

def correct_if_error(error_detected):
    """Apply correction if error is detected"""
    qc = QuantumCircuit(1)
    
    if error_detected:
        print("Error detected: Applying correction")
        qc.x(0)  # Flip bit if error
    else:
        print("No error: Skip correction")
    
    return qc

# Simulate detection
simulator = AerSimulator()
qc_detect = QuantumCircuit(1, 1)
qc_detect.h(0)
qc_detect.measure(0, 0)

result = simulator.run(qc_detect, shots=1).result()
measurement = list(result.get_counts().keys())[0]
error_detected = measurement == '1'

qc_corrected = correct_if_error(error_detected)

# ============================================================================
# 3. THREE-QUBIT REPETITION CODE
# ============================================================================
print("\n3. THREE-QUBIT REPETITION CODE")
print("-" * 60)

# Majority vote error correction
qc_rep = QuantumCircuit(3, 3)

# Encode logical |0⟩ as |000⟩
qc_rep.h(0)
qc_rep.cx(0, 1)  # Copy to qubit 1
qc_rep.cx(0, 2)  # Copy to qubit 2

# Measure all qubits
qc_rep.measure([0, 1, 2], [0, 1, 2])

print("Three-qubit repetition code:")
print(f"  Logical |0⟩ → |000⟩")
print(f"  Logical |1⟩ → |111⟩")

result_rep = simulator.run(qc_rep, shots=100).result()
counts_rep = result_rep.get_counts()

print("Measurement results (should be |000⟩ or |111⟩):")
for outcome, count in sorted(counts_rep.items()):
    print(f"  {outcome}: {count}")

# ============================================================================
# 4. MAJORITY VOTING DECODER
# ============================================================================
print("\n4. MAJORITY VOTING DECODER")
print("-" * 60)

def majority_vote_decode(three_bits):
    """Correct single-bit error using majority voting"""
    bit_list = [int(b) for b in three_bits]
    vote = 1 if sum(bit_list) >= 2 else 0
    return str(vote)

# Test cases
test_codes = ['000', '001', '010', '011', '100', '101', '110', '111']

print("Majority voting decoder:")
for code in test_codes:
    decoded = majority_vote_decode(code)
    corrected = '000' if decoded == '0' else '111'
    print(f"  {code} → {decoded} → {corrected}")

# ============================================================================
# 5. SYNDROME MEASUREMENT
# ============================================================================
print("\n5. SYNDROME MEASUREMENT")
print("-" * 60)

# Measure error syndrome without collapsing data
qc_syndrome = QuantumCircuit(3)

# Data qubits
qc_syndrome.x(0)  # Set to |1⟩
# qubits 1, 2 are |0⟩

# Calculate syndrome (parity checks)
# Syndrome 1: parity of qubits 0,1
# Syndrome 2: parity of qubits 0,2

print("Syndrome measurement (parity checks):")
print("  Syndrome 1: parity(q0, q1)")
print("  Syndrome 2: parity(q0, q2)")

# Results indicate which qubit has error:
# 00 = no error
# 01 = error on q2
# 10 = error on q1
# 11 = error on q0

syndrome_table = {
    '00': 'No error',
    '01': 'Error on q2',
    '10': 'Error on q1',
    '11': 'Error on q0'
}

print("\nSyndrome interpretation:")
for syndrome, error_location in syndrome_table.items():
    print(f"  Syndrome {syndrome}: {error_location}")

# ============================================================================
# 6. CONDITION-BASED ERROR MITIGATION
# ============================================================================
print("\n6. CONDITION-BASED ERROR MITIGATION")
print("-" * 60)

def mitigate_error(measured_state, expected_state=None):
    """Mitigate error in measured state"""
    
    if expected_state is None:
        expected_state = measured_state
    
    if measured_state != expected_state:
        print(f"Mismatch: measured {measured_state}, expected {expected_state}")
        # Apply error mitigation
        return expected_state
    else:
        print(f"Match: {measured_state}")
        return measured_state

# Test error mitigation
mitigate_error('00', '00')
mitigate_error('10', '00')

# ============================================================================
# 7. REPEATED MEASUREMENT FOR ERROR DETECTION
# ============================================================================
print("\n7. REPEATED MEASUREMENT FOR CONFIDENCE")
print("-" * 60)

def measure_with_confidence(qc, target_qubit, target_classbit, shots=100, threshold=0.75):
    """Measure qubit multiple times to get confident result"""
    
    result = simulator.run(qc, shots=shots).result()
    counts = result.get_counts()
    
    # Get probability of measuring 1
    count_one = counts.get('1', 0)
    prob_one = count_one / shots
    
    confidence = max(prob_one, 1 - prob_one)
    result_bit = '1' if prob_one > 0.5 else '0'
    
    print(f"Confidence: {confidence:.1%} for result '{result_bit}'")
    
    if confidence < threshold:
        print("Warning: Low confidence, may need remeasurement")
        return None
    
    return result_bit

qc_measure = QuantumCircuit(1, 1)
qc_measure.h(0)
qc_measure.measure(0, 0)

result_confident = measure_with_confidence(qc_measure, 0, 0)

# ============================================================================
# 8. LOGICAL ERROR DETECTION
# ============================================================================
print("\n8. LOGICAL ERROR DETECTION")
print("-" * 60)

def detect_logical_error(encoded_state, expected_logical_state):
    """Detect if logical state changed"""
    
    # Decode physical to logical
    bit_list = [int(b) for b in encoded_state]
    logical = '0' if sum(bit_list) < 1.5 else '1'
    
    if logical != expected_logical_state:
        print(f"Logical error detected: got {logical}, expected {expected_logical_state}")
        return True
    else:
        print(f"No logical error: {logical} matches {expected_logical_state}")
        return False

detect_logical_error('000', '0')
detect_logical_error('110', '0')
detect_logical_error('111', '1')

# ============================================================================
# 9. ITERATIVE ERROR CORRECTION
# ============================================================================
print("\n9. ITERATIVE ERROR CORRECTION")
print("-" * 60)

def iterative_correction(initial_state='0', max_iterations=3):
    """Correct by iterating detection and correction"""
    
    current_state = initial_state
    
    for iteration in range(max_iterations):
        print(f"\nIteration {iteration + 1}:")
        print(f"  Current state: {current_state}")
        
        # Simulate error detection
        qc = QuantumCircuit(1, 1)
        if current_state == '1':
            qc.x(0)
        
        # Measure
        qc.measure(0, 0)
        result = simulator.run(qc, shots=1).result()
        measured = list(result.get_counts().keys())[0]
        
        print(f"  Measured: {measured}")
        
        # Correct if needed
        if measured != initial_state:
            print(f"  Correcting...")
            current_state = initial_state
        else:
            print(f"  State correct!")
            return iteration + 1
    
    return max_iterations

iterations_needed = iterative_correction('1', max_iterations=3)

# ============================================================================
# 10. PRACTICAL EXAMPLE: BASIC HAMMING CODE
# ============================================================================
print("\n10. PRACTICAL EXAMPLE: BASIC BIT STRUCTURE")
print("-" * 60)

# Simplified error correction structure
qc_hamming = QuantumCircuit(4, 4)

# Data: 2 bits (positions 0, 1)
# Parity: 2 bits (positions 2, 3)

print("4-bit code structure:")
print("  Positions 0-1: Data bits")
print("  Positions 2-3: Parity bits")
print("  Can correct 1 single-bit error")

# Set data
qc_hamming.x(0)  # Set data bit 0
# data bit 1 is 0

# Calculate parities (simplified)
qc_hamming.cx(0, 2)  # Parity 1 from bit 0
qc_hamming.cx(1, 2)  # Include bit 1 in parity 1

qc_hamming.cx(0, 3)  # Parity 2 from bit 0
qc_hamming.cx(1, 3)  # Include bit 1 in parity 2

# Measure
qc_hamming.measure(range(4), range(4))

result_hamming = simulator.run(qc_hamming, shots=1).result()
counts_hamming = result_hamming.get_counts()

print("\nHamming code measurement:")
print(f"  Result: {list(counts_hamming.keys())[0]}")

print("\n" + "=" * 60)
print("END OF SECTION 5.4")
print("=" * 60)
