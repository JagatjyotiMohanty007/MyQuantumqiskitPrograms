"""
Section 6: Loops
File 34: While Loops and Adaptive Algorithms
Author: Qiskit Learning Path
Description: Using while loops for adaptive quantum algorithms and optimization.
"""

from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 6.2: WHILE LOOPS & ADAPTIVE ALGORITHMS")
print("=" * 60)

# ============================================================================
# 1. BASIC WHILE LOOP
# ============================================================================
print("\n1. BASIC WHILE LOOP")
print("-" * 60)

counter = 0
max_iterations = 5

print("Simple while loop (max 5 iterations):")
while counter < max_iterations:
    print(f"  Iteration {counter + 1}")
    counter += 1

# ============================================================================
# 2. WHILE LOOP WITH MEASUREMENT CONDITION
# ============================================================================
print("\n2. WHILE LOOP WITH MEASUREMENT CONDITION")
print("-" * 60)

simulator = AerSimulator()
target_state = '1'
attempt = 0
max_attempts = 10

print(f"Attempting to measure '{target_state}':")
while attempt < max_attempts:
    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.measure(0, 0)
    
    result = simulator.run(qc, shots=1).result()
    measurement = list(result.get_counts().keys())[0]
    
    attempt += 1
    print(f"  Attempt {attempt}: Measured {measurement}")
    
    if measurement == target_state:
        print(f"Success! Reached target state '{target_state}' in {attempt} attempts")
        break

if attempt == max_attempts:
    print(f"Failed to reach target after {max_attempts} attempts")

# ============================================================================
# 3. ITERATIVE CIRCUIT OPTIMIZATION
# ============================================================================
print("\n3. ITERATIVE CIRCUIT OPTIMIZATION")
print("-" * 60)

def optimize_circuit(target_prob=0.8):
    """Optimize rotation angle to reach target probability"""
    angle = 0
    step = np.pi / 10
    iteration = 0
    
    print(f"Optimizing angle to get P(1) ≥ {target_prob}:")
    
    while iteration < 20:
        qc = QuantumCircuit(1, 1)
        qc.ry(angle, 0)
        qc.measure(0, 0)
        
        result = simulator.run(qc, shots=100).result()
        counts = result.get_counts()
        prob_one = counts.get('1', 0) / 100
        
        print(f"  Iteration {iteration}: angle={angle:.3f}, P(1)={prob_one:.2f}")
        
        if prob_one >= target_prob:
            print(f"Target reached at iteration {iteration}!")
            return angle
        
        angle += step
        iteration += 1
    
    print("Max iterations reached")
    return angle

optimal_angle = optimize_circuit(0.75)

# ============================================================================
# 4. CONVERGENCE LOOPS
# ============================================================================
print("\n4. CONVERGENCE LOOP")
print("-" * 60)

def convergence_search(initial_angle=0, tolerance=0.01):
    """Binary search-like convergence"""
    low, high = 0, np.pi
    iteration = 0
    
    print(f"Convergence search (tolerance={tolerance}):")
    
    while (high - low) > tolerance and iteration < 20:
        mid = (low + high) / 2
        
        qc = QuantumCircuit(1, 1)
        qc.ry(mid, 0)
        qc.measure(0, 0)
        
        result = simulator.run(qc, shots=100).result()
        counts = result.get_counts()
        prob = counts.get('1', 0) / 100
        
        print(f"  Iteration {iteration}: angle={mid:.4f}, P(1)={prob:.3f}, range=[{low:.3f}, {high:.3f}]")
        
        if prob < 0.5:
            low = mid
        else:
            high = mid
        
        iteration += 1
    
    final_angle = (low + high) / 2
    print(f"Converged to angle: {final_angle:.4f}")
    return final_angle

convergence_search()

# ============================================================================
# 5. MONTE CARLO LOOP
# ============================================================================
print("\n5. MONTE CARLO ESTIMATION")
print("-" * 60)

def monte_carlo_estimate(num_samples=1000):
    """Estimate using repeated measurements"""
    total = 0
    iteration = 0
    
    print(f"Monte Carlo with {num_samples} samples:")
    
    while iteration < num_samples:
        qc = QuantumCircuit(1, 1)
        qc.h(0)
        qc.measure(0, 0)
        
        result = simulator.run(qc, shots=1).result()
        measurement = int(list(result.get_counts().keys())[0])
        total += measurement
        iteration += 1
        
        if (iteration + 1) % 250 == 0:
            current_prob = total / iteration
            print(f"  After {iteration} samples: P(1) ≈ {current_prob:.3f}")
    
    final_prob = total / num_samples
    print(f"Final estimate: P(1) = {final_prob:.3f}")
    return final_prob

estimated_prob = monte_carlo_estimate(1000)

# ============================================================================
# 6. FEEDBACK-BASED ADAPTATION
# ============================================================================
print("\n6. FEEDBACK-BASED ADAPTATION")
print("-" * 60)

def adaptive_algorithm(target_state='00', max_iterations=5):
    """Adapt parameters based on measurement feedback"""
    
    best_count = 0
    best_angle = 0
    iteration = 0
    
    print(f"Adaptive algorithm targeting '{target_state}':")
    
    while iteration < max_iterations:
        # Try different angle
        angle = np.pi * iteration / max_iterations
        
        qc = QuantumCircuit(2, 2)
        qc.ry(angle, 0)
        qc.ry(angle, 1)
        qc.measure([0, 1], [0, 1])
        
        result = simulator.run(qc, shots=100).result()
        counts = result.get_counts()
        
        target_count = counts.get(target_state, 0)
        print(f"  Iteration {iteration}: angle={angle:.3f}, count({target_state})={target_count}")
        
        if target_count > best_count:
            best_count = target_count
            best_angle = angle
        
        iteration += 1
    
    print(f"Best: angle={best_angle:.3f}, max count={best_count}")
    return best_angle

best_param = adaptive_algorithm()

# ============================================================================
# 7. LOOP EARLY TERMINATION
# ============================================================================
print("\n7. EARLY TERMINATION")
print("-" * 60)

def approximate_circuit(error_tolerance=0.1):
    """Build circuit until error is acceptable"""
    
    error = 1.0
    depth = 0
    max_depth = 10
    
    print(f"Building circuit until error < {error_tolerance}:")
    
    while error > error_tolerance and depth < max_depth:
        # Simulate circuit of given depth
        qc = QuantumCircuit(2, 2)
        
        for _ in range(depth):
            qc.h([0, 1])
            qc.cx(0, 1)
        
        qc.measure([0, 1], [0, 1])
        
        # Estimate error (simplified)
        result = simulator.run(qc, shots=100).result()
        counts = result.get_counts()
        
        # Error: deviation from |00⟩
        error = 1.0 - counts.get('00', 0) / 100
        
        print(f"  Depth {depth}: error={error:.3f}")
        depth += 1
        
        if error < error_tolerance:
            print(f"Error acceptable! Depth={depth}")
            break
    
    return depth

final_depth = approximate_circuit(0.15)

# ============================================================================
# 8. NESTED LOOPS WITH QUANTUM
# ============================================================================
print("\n8. NESTED LOOPS IN OPTIMIZATION")
print("-" * 60)

def nested_parameter_search():
    """Search over two parameters"""
    print("Grid search over two parameters:")
    
    best_result = 0
    best_params = (0, 0)
    
    for param1 in [0, np.pi/4, np.pi/2]:
        for param2 in [0, np.pi/4, np.pi/2]:
            qc = QuantumCircuit(2, 2)
            qc.ry(param1, 0)
            qc.ry(param2, 1)
            qc.cx(0, 1)
            qc.measure([0, 1], [0, 1])
            
            result = simulator.run(qc, shots=50).result()
            counts = result.get_counts()
            
            # Score: |11⟩ count
            score = counts.get('11', 0)
            
            if score > best_result:
                best_result = score
                best_params = (param1, param2)
            
            print(f"    param1={param1:.2f}, param2={param2:.2f}, |11⟩ count={score}")
    
    print(f"Best parameters: {best_params}")
    return best_params

best_params = nested_parameter_search()

# ============================================================================
# 10. PRACTICAL EXAMPLE: VARIATIONAL ALGORITHM
# ============================================================================
print("\n10. PRACTICAL: VARIATIONAL ALGORITHM")
print("-" * 60)

def simple_vqe(target_energy=0.0, learning_rate=0.1):
    """Simplified VQE-like optimization"""
    
    current_angle = 0
    energy = 1.0
    iteration = 0
    max_iterations = 20
    
    print("Variational algorithm (simplified):")
    print(f"Target energy: {target_energy}, Learning rate: {learning_rate}")
    
    while iteration < max_iterations and abs(energy - target_energy) > 0.01:
        # Prepare circuit
        qc = QuantumCircuit(1, 1)
        qc.ry(current_angle, 0)
        qc.measure(0, 0)
        
        # Measure energy (mock)
        result = simulator.run(qc, shots=100).result()
        counts = result.get_counts()
        energy = (counts.get('0', 0) - counts.get('1', 0)) / 100
        
        print(f"  Iteration {iteration}: angle={current_angle:.3f}, energy={energy:.3f}")
        
        # Update parameter
        if energy > target_energy:
            current_angle -= learning_rate
        else:
            current_angle += learning_rate
        
        iteration += 1
    
    print(f"Converged at iteration {iteration}")
    return current_angle

optimal = simple_vqe()

print("\n" + "=" * 60)
print("END OF SECTION 6.2")
print("=" * 60)
