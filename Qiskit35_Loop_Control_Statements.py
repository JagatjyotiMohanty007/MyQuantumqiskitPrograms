"""
Section 6: Loops
File 35: Loop Control (Break, Continue, Pass)
Author: Qiskit Learning Path
Description: Loop control statements in quantum circuit construction.
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 6.3: LOOP CONTROL STATEMENTS")
print("=" * 60)

# ============================================================================
# 1. BREAK STATEMENT
# ============================================================================
print("\n1. BREAK STATEMENT")
print("-" * 60)

simulator = AerSimulator()

print("Early exit from loop when condition met:")
target_found = False

for i in range(10):
    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.measure(0, 0)
    
    result = simulator.run(qc, shots=1).result()
    measurement = list(result.get_counts().keys())[0]
    
    print(f"  Attempt {i+1}: Measured {measurement}")
    
    if measurement == '1':
        print(f"  Found target! Breaking out of loop")
        target_found = True
        break

if not target_found:
    print("  Target not found after 10 attempts")

# ============================================================================
# 2. CONTINUE STATEMENT
# ============================================================================
print("\n2. CONTINUE STATEMENT")
print("-" * 60)

qc_main = QuantumCircuit(5)

print("Skip certain iterations with continue:")
for i in range(5):
    if i == 2:
        print(f"  Skipping qubit {i}")
        continue
    
    qc_main.h(i)
    print(f"  Applied H to qubit {i}")

print(f"Final circuit has H gates on qubits 0,1,3,4 (skipped 2)")

# ============================================================================
# 3. PASS STATEMENT
# ============================================================================
print("\n3. PASS STATEMENT")
print("-" * 60)

print("Use pass as placeholder:")
for i in range(3):
    if i == 1:
        pass  # Placeholder for future code
    else:
        print(f"  Processing iteration {i}")

# ============================================================================
# 4. BREAK WITH NESTED LOOPS
# ============================================================================
print("\n4. BREAK IN NESTED LOOPS")
print("-" * 60)

print("Breaking from nested loop:")
found = False

for i in range(3):
    for j in range(3):
        print(f"  Checking ({i},{j})")
        if i == 1 and j == 1:
            print("    Found target pair (1,1)!")
            found = True
            break
    
    if found:
        print("  Breaking outer loop too")
        break

# ============================================================================
# 5. CONTINUE IN NESTED LOOPS
# ============================================================================
print("\n5. CONTINUE IN NESTED LOOPS")
print("-" * 60)

qc_nested = QuantumCircuit(4, 4)

print("Skip certain pairs in nested loop:")
gate_count = 0

for i in range(4):
    for j in range(i+1, 4):
        if i == j:  # Skip same qubit
            continue
        
        if abs(i - j) > 2:  # Skip if too far apart
            continue
        
        qc_nested.cx(i, j)
        gate_count += 1
        print(f"  Added CX({i}, {j})")

print(f"Total gates added: {gate_count}")

# ============================================================================
# 6. LOOP WITH MULTIPLE EXIT CONDITIONS
# ============================================================================
print("\n6. MULTIPLE EXIT CONDITIONS")
print("-" * 60)

print("Loop with multiple break conditions:")
max_attempts = 20
max_failures = 3
failures = 0

for attempt in range(max_attempts):
    qc = QuantumCircuit(2, 2)
    qc.h([0, 1])
    qc.measure([0, 1], [0, 1])
    
    result = simulator.run(qc, shots=100).result()
    counts = result.get_counts()
    
    # Check for target state
    if '11' in counts:
        print(f"Attempt {attempt+1}: Found '11'! Breaking.")
        break
    else:
        failures += 1
        print(f"Attempt {attempt+1}: Not found. Failures: {failures}")
        
        if failures >= max_failures:
            print(f"Too many failures ({max_failures}). Breaking.")
            break

# ============================================================================
# 7. CONDITIONAL CONTINUE
# ============================================================================
print("\n7. CONDITIONAL CONTINUE")
print("-" * 60)

print("Continue based on conditions:")
qc_cond = QuantumCircuit(6)

for q in range(6):
    # Skip specific indices
    if q == 1 or q == 4:
        print(f"  Skipping qubit {q}")
        continue
    
    # Apply based on other conditions
    if q % 2 == 0:
        qc_cond.h(q)
        print(f"  Applied H to qubit {q}")
    else:
        qc_cond.x(q)
        print(f"  Applied X to qubit {q}")

# ============================================================================
# 8. LOOP WITH EARLY RETURN
# ============================================================================
print("\n8. LOOP WITH EARLY RETURN")
print("-" * 60)

def find_optimal_angle(target_prob=0.75):
    """Find optimal angle and return early"""
    for angle in np.linspace(0, np.pi, 10):
        qc = QuantumCircuit(1, 1)
        qc.ry(angle, 0)
        qc.measure(0, 0)
        
        result = simulator.run(qc, shots=100).result()
        counts = result.get_counts()
        prob = counts.get('1', 0) / 100
        
        print(f"  angle={angle:.3f}, P(1)={prob:.2f}")
        
        if prob >= target_prob:
            print(f"Target reached! Returning angle={angle:.3f}")
            return angle  # Early return
    
    print("Target not reached, returning None")
    return None

optimal = find_optimal_angle(0.6)

# ============================================================================
# 9. BREAK AND CONTINUE WITH MEASUREMENTS
# ============================================================================
print("\n9. BREAK/CONTINUE WITH MEASUREMENT FEEDBACK")
print("-" * 60)

print("Adaptive loop with measurement feedback:")
iterations = 0
max_iterations = 15
success = False

while iterations < max_iterations:
    qc = QuantumCircuit(1, 1)
    angle = np.pi * iterations / max_iterations
    qc.ry(angle, 0)
    qc.measure(0, 0)
    
    result = simulator.run(qc, shots=100).result()
    counts = result.get_counts()
    
    if iterations % 3 == 0:  # Print every 3rd
        print(f"  Iteration {iterations}: angle={angle:.3f}, counts={counts}")
    
    if counts.get('1', 0) > 80:  # Success threshold
        print(f"  Success at iteration {iterations}!")
        success = True
        break
    
    iterations += 1

if not success:
    print(f"  Did not reach success threshold after {max_iterations} iterations")

# ============================================================================
# 10. PRACTICAL EXAMPLE: ROBUST MEASUREMENT LOOP
# ============================================================================
print("\n10. PRACTICAL: ROBUST MEASUREMENT WITH CONTROL FLOW")
print("-" * 60)

def robust_prepare_state(target_state='1', max_tries=10, confidence=0.9):
    """Robustly prepare and verify state"""
    
    print(f"Preparing state: '{target_state}'")
    
    for attempt in range(max_tries):
        # Prepare state
        qc = QuantumCircuit(1, 1)
        
        if target_state == '1':
            qc.x(0)  # Prepare |1⟩
        
        qc.measure(0, 0)
        
        # Verify
        result = simulator.run(qc, shots=100).result()
        counts = result.get_counts()
        
        measured_state = '1' if counts.get('1', 0) > 50 else '0'
        prob = count.get(measured_state, 0) / 100 if measured_state in counts else 0
        
        print(f"  Attempt {attempt+1}: measured '{measured_state}', prob={prob:.2f}")
        
        if measured_state != target_state:
            print(f"    Wrong state, continuing...")
            continue
        
        if prob >= confidence:
            print(f"    Success! State confirmed with {prob:.0%} confidence")
            return True
        
        if attempt == max_tries - 1:
            print(f"    Failed to reach confidence threshold")
            break
    
    return False

success = robust_prepare_state('1', max_tries=3)

print("\n" + "=" * 60)
print("END OF SECTION 6.3")
print("=" * 60)
