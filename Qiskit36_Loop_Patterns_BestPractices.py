"""
Section 6: Loops
File 36: Loop Patterns and Best Practices
Author: Qiskit Learning Path
Description: Common loop patterns and best practices in quantum programming.
"""

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 6.4: LOOP PATTERNS & BEST PRACTICES")
print("=" * 60)

# ============================================================================
# 1. LOOP PATTERNS SUMMARY
# ============================================================================
print("\n1. COMMON LOOP PATTERNS")
print("-" * 60)

patterns = {
    "Layer pattern": "Loop through circuit layers",
    "Qubit pattern": "Loop through qubits applying gates",
    "Pair pattern": "Loop through qubit pairs for 2-qubit gates",
    "Sweep pattern": "Loop through parameter values",
    "Feedback pattern": "Loop with measurement feedback",
    "Optimization pattern": "Loop for parameter optimization"
}

for pattern, desc in patterns.items():
    print(f"  {pattern}: {desc}")

# ============================================================================
# 2. EFFICIENT QUBIT ITERATION
# ============================================================================
print("\n2. EFFICIENT QUBIT ITERATION")
print("-" * 60)

qr = QuantumRegister(5, 'q')
qc = QuantumCircuit(qr)

print("Method 1: Direct range iteration")
for i in range(len(qr)):
    qc.h(qr[i])

print("Method 2: Iterate over register")
qc2 = QuantumCircuit(5)
for qubit in range(5):
    qc2.h(qubit)

print("Method 3: Using enumerate")
qc3 = QuantumCircuit(5)
for idx, _ in enumerate(range(5)):
    qc3.h(idx)

# ============================================================================
# 3. TWO-QUBIT GATE LOOPS
# ============================================================================
print("\n3. TWO-QUBIT GATE PATTERNS")
print("-" * 60)

n_qubits = 4

# Pattern 1: Adjacent pairs
qc_adj = QuantumCircuit(n_qubits)
print("Adjacent pairs:")
for i in range(n_qubits - 1):
    qc_adj.cx(i, i+1)
    print(f"  CX({i}, {i+1})")

# Pattern 2: All pairs
qc_all = QuantumCircuit(n_qubits)
print("\nAll pairs (complete graph):")
for i in range(n_qubits):
    for j in range(i+1, n_qubits):
        qc_all.cx(i, j)
        print(f"  CX({i}, {j})")

# Pattern 3: Star topology
qc_star = QuantumCircuit(n_qubits)
center = 0
print(f"\nStar topology (center={center}):")
for i in range(n_qubits):
    if i != center:
        qc_star.cx(center, i)
        print(f"  CX({center}, {i})")

# ============================================================================
# 4. PARAMETER SWEEP
# ============================================================================
print("\n4. PARAMETER SWEEP LOOPS")
print("-" * 60)

simulator = AerSimulator()
results = []

print("Sweeping rotation angle:")
for angle in np.linspace(0, 2*np.pi, 5):
    qc = QuantumCircuit(1, 1)
    qc.ry(angle, 0)
    qc.measure(0, 0)
    
    result = simulator.run(qc, shots=100).result()
    counts = result.get_counts()
    prob_one = counts.get('1', 0) / 100
    results.append((angle, prob_one))
    
    print(f"  angle={angle:.2f}: P(1)={prob_one:.2f}")

# ============================================================================
# 5. NESTED LOOP OPTIMIZATION
# ============================================================================
print("\n5. NESTED LOOP OPTIMIZATION")
print("-" * 60)

best_score = 0
best_params = None

print("Grid search over two parameters:")
params1 = [0, np.pi/4, np.pi/2, 3*np.pi/4, np.pi][:3]  # Sample
params2 = [0, np.pi/4, np.pi/2, 3*np.pi/4, np.pi][:3]

for p1 in params1:
    for p2 in params2:
        # Build circuit
        qc = QuantumCircuit(2, 2)
        qc.ry(p1, 0)
        qc.ry(p2, 1)
        qc.cx(0, 1)
        qc.measure([0, 1], [0, 1])
        
        result = simulator.run(qc, shots=50).result()
        counts = result.get_counts()
        score = counts.get('11', 0)  # Count |11⟩
        
        if score > best_score:
            best_score = score
            best_params = (p1, p2)
        
        print(f"  f({p1:.2f}, {p2:.2f}) = {score}")

print(f"Best: {best_params} with score {best_score}")

# ============================================================================
# 6. LOOP WITH TRACKING AND LOGGING
# ============================================================================
print("\n6. LOOP WITH TRACKING")
print("-" * 60)

log = []

print("Loop with history tracking:")
for iteration in range(5):
    qc = QuantumCircuit(1, 1)
    angle = np.pi * iteration / 5
    qc.ry(angle, 0)
    qc.measure(0, 0)
    
    result = simulator.run(qc, shots=100).result()
    counts = result.get_counts()
    
    entry = {
        'iteration': iteration,
        'angle': angle,
        'counts': dict(counts)
    }
    log.append(entry)
    print(f"  Iteration {iteration}: {dict(counts)}")

# Analyze log
print("\nLog analysis:")
for entry in log[:3]:
    print(f"  Iter {entry['iteration']}: angle={entry['angle']:.2f}")

# ============================================================================
# 7. LOOP PERFORMANCE OPTIMIZATION
# ============================================================================
print("\n7. LOOP PERFORMANCE")
print("-" * 60)

# Build circuit efficiently
import time

print("Method 1: Build gate-by-gate")
start = time.time()
qc_slow = QuantumCircuit(10)
for i in range(10):
    qc_slow.h(i)
for i in range(9):
    qc_slow.cx(i, i+1)
time1 = time.time() - start
print(f"  Time: {time1*1000:.3f} ms, Size: {qc_slow.size()}")

print("Method 2: Batch operations")
start = time.time()
qc_fast = QuantumCircuit(10)
qc_fast.h(list(range(10)))  # Batch
for i in range(0, 9, 2):
    qc_fast.cx(i, i+1)
time2 = time.time() - start
print(f"  Time: {time2*1000:.3f} ms, Size: {qc_fast.size()}")

# ============================================================================
# 8. ERROR HANDLING IN LOOPS
# ============================================================================
print("\n8. ERROR HANDLING IN LOOPS")
print("-" * 60)

print("Safe parameter loop:")
angles = [0, np.pi/4, np.pi/2, np.pi, 2*np.pi, np.inf]  # Including invalid

for angle in angles:
    try:
        if not np.isfinite(angle):
            print(f"  Invalid angle: {angle}, skipping")
            continue
        
        qc = QuantumCircuit(1)
        qc.ry(angle, 0)
        print(f"  Valid angle {angle:.2f}: OK")
    except Exception as e:
        print(f"  Error with angle {angle}: {e}")

# ============================================================================
# 9. ADAPTIVE LOOP LENGTH
# ============================================================================
print("\n9. ADAPTIVE LOOP LENGTH")
print("-" * 60)

def adaptive_depth_search(target_probability=0.8):
    """Determine required depth adaptively"""
    
    print(f"Finding depth for P(target)={target_probability}")
    
    depth = 0
    max_depth = 10
    
    while depth < max_depth:
        qc = QuantumCircuit(2, 2)
        
        # Build circuit with 'depth' layers
        for _ in range(depth):
            qc.h([0, 1])
            qc.cx(0, 1)
        
        qc.measure([0, 1], [0, 1])
        
        result = simulator.run(qc, shots=100).result()
        counts = result.get_counts()
        
        # Check target
        target_prob = (counts.get('00', 0) + counts.get('11', 0)) / 100
        
        print(f"  Depth {depth}: P(target)={target_prob:.2f}")
        
        if target_prob >= target_probability:
            print(f"Required depth: {depth}")
            return depth
        
        depth += 1
    
    return max_depth

required_depth = adaptive_depth_search(0.7)

# ============================================================================
# 10. PRACTICAL EXAMPLE: FULL OPTIMIZATION WORKFLOW
# ============================================================================
print("\n10. PRACTICAL: COMPLETE OPTIMIZATION")
print("-" * 60)

def full_optimization_loop():
    """Complete VQE-like optimization"""
    
    print("Full optimization workflow:")
    
    # Initialize
    params = [0.1, 0.2]  # Two angles
    best_energy = float('inf')
    learning_rate = 0.01
    
    for epoch in range(3):
        print(f"\nEpoch {epoch+1}:")
        
        # Parameter sweep
        for param_idx in range(len(params)):
            # Evaluate energy
            qc = QuantumCircuit(1, 1)
            qc.ry(params[param_idx], 0)
            qc.measure(0, 0)
            
            result = simulator.run(qc, shots=100).result()
            counts = result.get_counts()
            energy = (counts.get('0', 0) - counts.get('1', 0)) / 100
            
            print(f"  Param {param_idx}: {params[param_idx]:.3f}, energy={energy:.3f}")
            
            # Update (gradient-free)
            if energy < best_energy:
                best_energy = energy
            else:
                params[param_idx] += learning_rate
    
    print(f"\nFinal energy: {best_energy:.3f}")

full_optimization_loop()

print("\n" + "=" * 60)
print("END OF SECTION 6.4")
print("=" * 60)
