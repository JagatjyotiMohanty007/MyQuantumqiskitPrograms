"""
Section 10: Quantum Circuits and 4 Simulators
File 49: Aer Simulator - QASM
Author: Qiskit Learning Path
Description: Using AerSimulator with QASM method for measurement simulation.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import numpy as np
from collections import Counter

print("=" * 60)
print("SECTION 10.3: AER SIMULATOR - QASM (MEASUREMENT-BASED)")
print("=" * 60)

# ============================================================================
# 1. QASM SIMULATOR BASICS
# ============================================================================
print("\n1. QASM SIMULATOR BASICS")
print("-" * 60)

# Create a circuit with measurement
qc = QuantumCircuit(2, 2)
qc.h(0)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])

print("Circuit with measurement:")
print(qc)

# Create QASM simulator
simulator = AerSimulator(method='qasm')

print("\nSimulating with QASM method (shots=1024):")

# Run with multiple shots
result = simulator.run(qc, shots=1024).result()
counts = result.get_counts()

print(f"Measurement results: {counts}")

# ============================================================================
# 2. SHOT-DEPENDENT RESULTS
# ============================================================================
print("\n2. SHOT-DEPENDENT RESULTS")
print("-" * 60)

qc_bell = QuantumCircuit(2, 2)
qc_bell.h(0)
qc_bell.cx(0, 1)
qc_bell.measure([0, 1], [0, 1])

print("Bell state measurement with different shot counts:")

for shots in [10, 100, 1000]:
    result = simulator.run(qc_bell, shots=shots).result()
    counts = result.get_counts()
    
    print(f"\nShots={shots}:")
    total = sum(counts.values())
    for state, count in sorted(counts.items()):
        percentage = 100 * count / total
        print(f"  |{state}⟩: {count:4d} ({percentage:.1f}%)")

# ============================================================================
# 3. PROBABILITY DISTRIBUTIONS
# ============================================================================
print("\n3. PROBABILITY DISTRIBUTIONS")
print("-" * 60)

qc_angle = QuantumCircuit(1, 1)
qc_angle.ry(np.pi/4, 0)
qc_angle.measure(0, 0)

result = simulator.run(qc_angle, shots=10000).result()
counts = result.get_counts()

print("RY(π/4) gate measurement statistics:")
print(f"Results: {counts}")

prob_0 = counts.get('0', 0) / 10000
prob_1 = counts.get('1', 0) / 10000

print(f"P(0): {prob_0:.3f}")
print(f"P(1): {prob_1:.3f}")

# Theoretical: E[RY(θ)] = cos(θ/2) for |1⟩
theoretical_prob = (1 - np.cos(np.pi/4)) / 2
print(f"Theoretical P(1): {theoretical_prob:.3f}")

# ============================================================================
# 4. MULTI-QUBIT STATISTICS
# ============================================================================
print("\n4. MULTI-QUBIT STATISTICS")
print("-" * 60)

qc_multi = QuantumCircuit(3, 3)
qc_multi.h([0, 1, 2])  # Uniform superposition
qc_multi.measure([0, 1, 2], [0, 1, 2])

result = simulator.run(qc_multi, shots=1000).result()
counts = result.get_counts()

print("3-qubit uniform superposition:")
print("All 8 states should have ~12.5% probability")

for state in sorted(counts.keys()):
    count = counts[state]
    prob = 100 * count / 1000
    print(f"  |{state}⟩: {prob:5.1f}%")

# ============================================================================
# 5. PARTIAL MEASUREMENTS
# ============================================================================
print("\n5. PARTIAL MEASUREMENTS")
print("-" * 60)

qc_partial = QuantumCircuit(3, 2)
qc_partial.h([0, 1, 2])
qc_partial.cx(0, 1)
qc_partial.measure([1, 2], [0, 1])  # Only measure 2 qubits

result = simulator.run(qc_partial, shots=1000).result()
counts = result.get_counts()

print("Measuring only qubits 1 and 2:")
print(f"Results: {counts}")

# ============################################################################
# 6. CONDITIONAL CIRCUITS WITH QASM
# ============================================================================
print("\n6. CONDITIONAL MEASUREMENT")
print("-" * 60)

from qiskit.circuit import ControlFlowOp

qc_cond = QuantumCircuit(2, 2)
qc_cond.h(0)
qc_cond.measure(0, 0)

# Classical bit will be 0 or 1
# We can't do classical conditionals in QASM easily, but we show structure
qc_cond.x(1)  # Apply X if in certain state (classical if not available in QASM)
qc_cond.measure(1, 1)

result = simulator.run(qc_cond, shots=500).result()
counts = result.get_counts()

print("Simple measurement structure:")
print(f"Results: {counts}")

# ============================================================================
# 7. AVERAGING AND STATISTICS
# ============================================================================
print("\n7. STATISTICAL ANALYSIS")
print("-" * 60)

def run_multiple_times(circuit, shots=500, repeats=5):
    """Run multiple times and analyze consistency"""
    all_results = []
    
    for run_num in range(repeats):
        result = simulator.run(circuit, shots=shots).result()
        counts = result.get_counts()
        all_results.append(counts)
    
    return all_results

qc_test = QuantumCircuit(1, 1)
qc_test.ry(np.pi/3, 0)
qc_test.measure(0, 0)

print("Running same circuit 5 times (500 shots each):")

results = run_multiple_times(qc_test)

for i, counts in enumerate(results):
    prob_1 = counts.get('1', 0) / 500
    print(f"  Run {i+1}: P(1) = {prob_1:.3f}, counts={counts}")

# ============================================================================
# 8. EIGENVALUE MEASUREMENT SIMULATION
# ============================================================================
print("\n8. OBSERVABLES AND MEASUREMENT")
print("-" * 60)

# Measure in Z basis
qc_z = QuantumCircuit(1, 1)
qc_z.ry(np.pi/2, 0)
qc_z.measure(0, 0)

result_z = simulator.run(qc_z, shots=1000).result()
counts_z = result_z.get_counts()

print("Measuring in Z basis after RY(π/2):")
for state, count in sorted(counts_z.items()):
    prob = 100 * count / 1000
    print(f"  |{state}⟩: {prob:.1f}%")

# ============================================================================
# 9. REPEATED EXPERIMENTS
# ============================================================================
print("\n9. REPEATED EXPERIMENTS")
print("-" * 60)

qc_repeat = QuantumCircuit(2, 2)
qc_repeat.h(0)
qc_repeat.cx(0, 1)
qc_repeat.measure([0, 1], [0, 1])

print("100 independent experiments (100 shots each):")

experiment_results = []
for exp in range(10):
    result = simulator.run(qc_repeat, shots=100).result()
    counts = result.get_counts()
    
    # Calculate statistics
    prob_00 = counts.get('00', 0) / 100
    prob_11 = counts.get('11', 0) / 100
    experiment_results.append((prob_00, prob_11))
    
    if exp < 3:  # Show first 3
        print(f"  Exp {exp+1}: |00⟩={prob_00:.2f}, |11⟩={prob_11:.2f}")

# Calculate average
avg_00 = np.mean([r[0] for r in experiment_results])
avg_11 = np.mean([r[1] for r in experiment_results])
print(f"  Average: |00⟩={avg_00:.3f}, |11⟩={avg_11:.3f}")

# ============================================================================
# 10. PRACTICAL: QUANTUM STATE TOMOGRAPHY
# ============================================================================
print("\n10. PRACTICAL: QUANTUM STATE TOMOGRAPHY")
print("-" * 60)

def tomography_measurement(qc_prep, shots=1000):
    """Measure circuit in Z, X, Y bases"""
    num_qubits = qc_prep.num_qubits
    
    # Z basis measurement (default)
    qc_z = qc_prep.copy()
    qc_z.add_register(ClassicalRegister(num_qubits, 'c'))
    qc_z.measure(range(num_qubits), range(num_qubits))
    result_z = simulator.run(qc_z, shots=shots).result()
    
    # X basis measurement (add H before measurement)
    qc_x = qc_prep.copy()
    qc_x.add_register(ClassicalRegister(num_qubits, 'c'))
    qc_x.h(range(num_qubits))
    qc_x.measure(range(num_qubits), range(num_qubits))
    result_x = simulator.run(qc_x, shots=shots).result()
    
    return {
        'Z': result_z.get_counts(),
        'X': result_x.get_counts(),
    }

# Prepare a state
qc_prep = QuantumCircuit(1)
qc_prep.ry(np.pi/4, 0)

print("Tomography of RY(π/4)|0⟩:")
tomo_results = tomography_measurement(qc_prep, shots=5000)

print("\nZ-basis results:", dict(sorted(tomo_results['Z'].items())))
print("X-basis results:", dict(sorted(tomo_results['X'].items())))

print("\n" + "=" * 60)
print("END OF SECTION 10.3")
print("=" * 60)
