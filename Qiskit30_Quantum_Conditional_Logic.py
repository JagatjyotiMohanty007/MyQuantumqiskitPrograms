"""
Section 5: Conditional Logic
File 30: Quantum Conditional Logic (Mid-Circuit Conditions)
Author: Qiskit Learning Path
Description: Dynamic circuits and mid-circuit measurements (requires newer Qiskit).
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 5.2: QUANTUM CONDITIONAL LOGIC")
print("=" * 60)

# ============================================================================
# 1. DYNAMIC CIRCUITS OVERVIEW
# ============================================================================
print("\n1. DYNAMIC CIRCUITS OVERVIEW")
print("-" * 60)
print("Dynamic circuits allow mid-circuit measurements and conditional operations")
print("Features:")
print("  - Measure in middle of circuit")
print("  - Branch based on measurement result")
print("  - Adaptive quantum algorithms")
print("  - Real-time feedback")

# ============================================================================
# 2. MID-CIRCUIT MEASUREMENT
# ============================================================================
print("\n2. MID-CIRCUIT MEASUREMENT")
print("-" * 60)

# Create circuit with mid-circuit measurement
qc_mid = QuantumCircuit(2, 1)

# First part of circuit
qc_mid.h(0)
print("Step 1: Apply Hadamard to qubit 0")

# Measure mid-circuit
qc_mid.measure(0, 0)
print("Step 2: Measure qubit 0 into classical bit 0")

# Conditional operation after measurement
qc_mid.x(1)
print("Step 3: Apply X gate to qubit 1 (unconditionally)")

print(f"\nMid-circuit measurement circuit:\n{qc_mid}")

# ============================================================================
# 3. CONDITIONAL OPERATIONS ON CLASSICAL BITS
# ============================================================================
print("\n3. CONDITIONAL GATE APPLICATION")
print("-" * 60)

# Create circuit with conditional gate application
qc_cond_gate = QuantumCircuit(2, 1)

qc_cond_gate.h(0)
qc_cond_gate.measure(0, 0)
# In newer Qiskit with dynamic circuits support:

with qc_cond_gate.if_test((qc_cond_gate.clbits[0], 1)):
    qc_cond_gate.x(1)


print("Circuit structure for conditional gates:")
print("  1. Measure qubit into classical bit")
print("  2. Apply gates conditional on classical bit value")
print("  3. Can chain multiple conditions")

# ============================================================================
# 4. MEASUREMENT AND BRANCHING
# ============================================================================
print("\n4. MEASUREMENT AND BRANCHING")
print("-" * 60)

# Two-qubit measurement with potential branching
qc_branch = QuantumCircuit(3, 2)

# Create superposition
qc_branch.h([0, 1])

# Measure first two qubits
qc_branch.measure([0, 1], [0, 1])

# Conditional operations (pseudo-code style)
print("Branch logic:")
print("  IF bit[0] == 0 AND bit[1] == 0:")
print("    Apply gate sequence A")
print("  ELIF bit[0] == 1 AND bit[1] == 0:")
print("    Apply gate sequence B")
print("  ELSE:")
print("    Apply gate sequence C")

# ============================================================================
# 5. REPEATED MEASUREMENT PATTERN
# ============================================================================
print("\n5. REPEATED MEASUREMENT PATTERN")
print("-" * 60)

# Pattern for repeated measurements
qc_repeat = QuantumCircuit(1, 2)

qc_repeat.h(0)
qc_repeat.measure(0, 0)  # First measurement
qc_repeat.measure(0, 1)  # Second measurement (result will be same as first)

print("Repeated measurement circuit:")
print(f"{qc_repeat}")
print("Note: Second measurement returns same result as first (state collapsed)")

# ============================================================================
# 6. SEQUENTIAL MEASUREMENTS
# ============================================================================
print("\n6. SEQUENTIAL MEASUREMENTS")
print("-" * 60)

qc_seq = QuantumCircuit(3, 3)

# Measure qubit 0
qc_seq.h(0)
qc_seq.measure(0, 0)

# Based on qubit 0 measurement, apply gates to qubit 1
qc_seq.h(1)
qc_seq.measure(1, 1)

# Based on qubit 1 measurement, apply gates to qubit 2
qc_seq.h(2)
qc_seq.measure(2, 2)

print("Sequential measurement pattern:")
print(f"{qc_seq}")
print("Each measurement outcome informs next step")

# ============================================================================
# 7. FEEDBACK MECHANISM
# ============================================================================
print("\n7. FEEDBACK MECHANISM")
print("-" * 60)

print("Simple feedback loop structure:")
print("  REPEAT:")
print("    1. Prepare quantum state")
print("    2. Apply unitary operations")
print("    3. Measure")
print("    4. IF result == target:")
print("         BREAK")
print("       ELSE:")
print("         Adjust circuit parameters")

# ============================================================================
# 8. POST-SELECTION WITH CONDITIONS
# ============================================================================
print("\n8. POST-SELECTION")
print("-" * 60)

# Create circuit that measures and selects specific outcomes
qc_postselect = QuantumCircuit(2, 2)

qc_postselect.h([0, 1])
qc_postselect.cx(0, 1)  # Create entanglement
qc_postselect.measure([0, 1], [0, 1])

print("Post-selection circuit:")
print(f"{qc_postselect}")

# Simulate and filter results
simulator = AerSimulator()
result = simulator.run(qc_postselect, shots=1000).result()
counts = result.get_counts()

# Filter for specific outcomes
target_states = ['00', '11']  # Bell states
filtered_counts = {state: count for state, count in counts.items() 
                  if state in target_states}

print(f"\nFull measurement results: {counts}")
print(f"Post-selected results (Bell states): {filtered_counts}")

# ============================================================================
# 9. CONDITIONAL PHASE APPLICATION
# ============================================================================
print("\n9. CONDITIONAL PHASE OPERATION")
print("-" * 60)

qc_cphase = QuantumCircuit(2, 1)

# Create superposition
qc_cphase.h([0, 1])

# Measure first qubit
qc_cphase.measure(0, 0)

# Conditionally apply phase to second qubit based on first measurement
print("Conditional phase gate structure:")
print("  IF measurement[0] == '1':")
print("    Apply phase gate to qubit 1")
print("  ELSE:")
print("    Skip phase gate")

# ============================================================================
# 10. ADAPTIVE ALGORITHM EXAMPLE
# ============================================================================
print("\n10. ADAPTIVE ALGORITHM EXAMPLE")
print("-" * 60)

def adaptive_variational_circuit(iterations=3):
    """Simple adaptive algorithm"""
    print(f"Running adaptive algorithm for {iterations} iterations\n")
    
    for i in range(iterations):
        # Create circuit
        qc = QuantumCircuit(2, 1)
        angle = np.pi / (i + 1)
        
        qc.ry(angle, 0)
        qc.cx(0, 1)
        qc.measure(0, 0)
        
        # Simulate
        result = simulator.run(qc, shots=100).result()
        counts = result.get_counts()
        
        # Analyze
        prob_zero = counts.get('0', 0) / 100
        print(f"Iteration {i+1}: Angle={angle:.3f}, P(|0⟩)={prob_zero:.3f}")
        
        # Adaptive decision
        if prob_zero > 0.7:
            print(f"  → Target probability reached!")
            break
    
    print("Algorithm complete")

adaptive_variational_circuit()

print("\n" + "=" * 60)
print("END OF SECTION 5.2")
print("=" * 60)
