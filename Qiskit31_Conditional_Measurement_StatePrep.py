"""
Section 5: Conditional Logic
File 31: Conditional Measurement and State Preparation
Author: Qiskit Learning Path
Description: Conditional state preparation and measurement strategies.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 5.3: CONDITIONAL MEASUREMENT & STATE PREPARATION")
print("=" * 60)

# ============================================================================
# 1. MEASUREMENT-BASED STATE PREPARATION
# ============================================================================
print("\n1. MEASUREMENT-BASED STATE PREPARATION")
print("-" * 60)

def prepare_target_state(target_state):
    """Prepare quantum state conditioned on measurement"""
    simulator = AerSimulator()
    
    while True:
        qc = QuantumCircuit(1, 1)
        qc.h(0)
        qc.measure(0, 0)
        
        result = simulator.run(qc, shots=1).result()
        measurement = list(result.get_counts().keys())[0]
        
        if measurement == target_state:
            return qc, measurement
        # Retry if we don't get target state (probabilistic)

print("Measurement-based state preparation:")
print("  1. Prepare state")
print("  2. Measure")
print("  3. IF measurement != target: RETRY")

# ============================================================================
# 2. CONDITIONAL MEASUREMENT WITH ENTANGLEMENT
# ============================================================================
print("\n2. CONDITIONAL MEASUREMENT WITH ENTANGLEMENT")
print("-" * 60)

qc_entangle = QuantumCircuit(2, 2)

# Create Bell pair
qc_entangle.h(0)
qc_entangle.cx(0, 1)

# Measure
qc_entangle.measure([0, 1], [0, 1])

simulator = AerSimulator()
result = simulator.run(qc_entangle, shots=100).result()
counts = result.get_counts()

print("Entangled measurement outcomes:")
for outcome, count in counts.items():
    print(f"  {outcome}: {count} times")
print("Notice: Always get 00 or 11 (correlated)")

# ============================================================================
# 3. POSTSELECTION STRATEGIES
# ============================================================================
print("\n3. POSTSELECTION STRATEGIES")
print("-" * 60)

# Create superposition and select specific basis states
qc_postselect = QuantumCircuit(3, 3)

qc_postselect.h([0, 1, 2])
qc_postselect.measure([0, 1, 2], [0, 1, 2])

result_ps = simulator.run(qc_postselect, shots=1000).result()
counts_ps = result_ps.get_counts()

# Define which states to keep
accepted_states = ['001', '010', '100']  # Single 1s only
postselected = {state: count for state, count in counts_ps.items() 
               if state in accepted_states}

print(f"All outcomes: {dict(list(counts_ps.items())[:5])}...")
print(f"Postselected (single 1): {postselected}")

# ============================================================================
# 4. MEASUREMENT-DEPENDENT STATE COLLAPSE
# ============================================================================
print("\n4. MEASUREMENT-DEPENDENT COLLAPSE")
print("-" * 60)

qc_collapse = QuantumCircuit(2, 2)

# Create superposition
qc_collapse.h([0, 1])

# First measurement collapses state
qc_collapse.measure(0, 0)

# Second measurement on collapsed qubit
qc_collapse.measure(0, 1)

print("State collapse sequence:")
print("  1. Create superposition")
print("  2. Measure qubit 0 → collapses to |0⟩ or |1⟩")
print("  3. Measure same qubit again → always same result")

result_col = simulator.run(qc_collapse, shots=100).result()
counts_col = result_col.get_counts()
print(f"Results (both measurements same): {counts_col}")

# ============================================================================
# 5. CONDITIONAL GATE SELECTION
# ============================================================================
print("\n5. CONDITIONAL GATE SELECTION")
print("-" * 60)

def apply_conditional_correction(measurement_result):
    """Apply gates based on measurement"""
    qc = QuantumCircuit(2, 1)
    qc.h(0)
    qc.measure(0, 0)
    
    # Conditional logic
    if measurement_result == '0':
        qc.x(1)    # Apply X
    elif measurement_result == '1':
        qc.z(1)    # Apply Z
    
    return qc

qc_before = apply_conditional_correction('0')
qc_after = apply_conditional_correction('1')

print("Measurement '0' → Apply X gate")
print("Measurement '1' → Apply Z gate")

# ============================================================================
# 6. MEASUREMENT FEEDBACK LOOP
# ============================================================================
print("\n6. MEASUREMENT FEEDBACK LOOP")
print("-" * 60)

def feedback_optimization(goal_measurement='0', max_tries=5):
    """Optimize circuit using measurement feedback"""
    
    for attempt in range(max_tries):
        # Create circuit with varying angle
        qc = QuantumCircuit(1, 1)
        angle = np.pi * attempt / max_tries
        qc.ry(angle, 0)
        qc.measure(0, 0)
        
        # Get result
        result = simulator.run(qc, shots=100).result()
        counts = result.get_counts()
        
        goal_count = counts.get(goal_measurement, 0)
        goal_prob = goal_count / 100
        
        print(f"Attempt {attempt+1}: angle={angle:.2f}, P({goal_measurement})={goal_prob:.2f}")
        
        if goal_prob >= 0.8:
            print(f"Goal reached at attempt {attempt+1}!")
            return attempt + 1
    
    return None

result_fb = feedback_optimization('1', max_tries=5)

# ============================================================================
# 7. BINARY SEARCH WITH MEASUREMENTS
# ============================================================================
print("\n7. BINARY SEARCH OPTIMIZATION")
print("-" * 60)

def binary_search_angle(target_prob=0.75, precision=5):
    """Use binary search to find optimal rotation angle"""
    
    low, high = 0, np.pi
    iteration = 0
    
    while iteration < precision:
        mid = (low + high) / 2
        
        qc = QuantumCircuit(1, 1)
        qc.ry(mid, 0)
        qc.measure(0, 0)
        
        result = simulator.run(qc, shots=100).result()
        counts = result.get_counts()
        prob_one = counts.get('1', 0) / 100
        
        print(f"Iteration {iteration+1}: angle={mid:.3f}, P(1)={prob_one:.3f}")
        
        if prob_one < target_prob:
            low = mid
        else:
            high = mid
        
        iteration += 1
    
    final_angle = (low + high) / 2
    print(f"Final angle: {final_angle:.4f}")
    return final_angle

print("Binary search for optimal angle:")
optimal_angle = binary_search_angle()

# ============================================================================
# 8. MULTI-OUTCOME POSTSELECTION
# ============================================================================
print("\n8. MULTI-OUTCOME POSTSELECTION")
print("-" * 60)

qc_multi = QuantumCircuit(2, 2)
qc_multi.h([0, 1])
qc_multi.measure([0, 1], [0, 1])

result_multi = simulator.run(qc_multi, shots=400).result()
counts_multi = result_multi.get_counts()

# Different postselection criteria
criteria = {
    'equal_0': lambda x: x.count('0') == len(x),           # All 0s
    'equal_1': lambda x: x.count('1') == len(x),           # All 1s
    'mixed': lambda x: '0' in x and '1' in x,              # Mixed
    'first_bit_zero': lambda x: x[0] == '0'                # First bit is 0
}

print("Different postselection filters:")
for criterion_name, criterion_func in criteria.items():
    filtered = {state: count for state, count in counts_multi.items() 
               if criterion_func(state)}
    total = sum(filtered.values())
    print(f"  {criterion_name}: {total} outcomes")

# ============================================================================
# 9. CONDITIONAL STATE RECONSTRUCTION
# ============================================================================
print("\n9. STATE RECONSTRUCTION WITH CONDITIONS")
print("-" * 60)

def reconstruct_state_from_measurements(n_qubits=2, num_measurements=500):
    """Reconstruct state by collecting conditionally on measurement"""
    
    qc = QuantumCircuit(n_qubits, n_qubits)
    qc.h(range(n_qubits))
    qc.measure(range(n_qubits), range(n_qubits))
    
    result = simulator.run(qc, shots=num_measurements).result()
    counts = result.get_counts()
    
    # Sort by probability
    sorted_outcomes = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    
    print(f"State reconstruction from {num_measurements} measurements:")
    for outcome, count in sorted_outcomes[:5]:
        prob = count / num_measurements
        print(f"  |{outcome}⟩: {prob:.3f}")

reconstruct_state_from_measurements()

# ============================================================================
# 10. PRACTICAL EXAMPLE: GROVER'S ALGORITHM STRUCTURE
# ============================================================================
print("\n10. PRACTICAL: SEARCH ALGORITHM STRUCTURE")
print("-" * 60)

def simplified_search_algorithm(target='11', iterations=2):
    """Simplified search-like algorithm"""
    
    print(f"Searching for state: {target}")
    
    for iteration in range(iterations):
        qc = QuantumCircuit(2, 2)
        
        # Create superposition
        qc.h([0, 1])
        
        # Mark target (simplified oracle)
        if target == '11':
            qc.z([0, 1])
        
        # Measurement
        qc.measure([0, 1], [0, 1])
        
        # Run
        result = simulator.run(qc, shots=100).result()
        counts = result.get_counts()
        
        target_prob = counts.get(target, 0) / 100
        print(f"  Iteration {iteration+1}: P({target})={target_prob:.2f}")
        
        if target_prob > 0.5:
            print(f"  Target found!")
            break

simplified_search_algorithm()

print("\n" + "=" * 60)
print("END OF SECTION 5.3")
print("=" * 60)
