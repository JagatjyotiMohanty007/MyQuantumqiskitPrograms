"""
Section 10: Quantum Circuits and 4 Simulators
File 48: Aer Simulator - Statevector
Author: Qiskit Learning Path
Description: Using AerSimulator with statevector method.
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import numpy as np

print("=" * 60)
print("SECTION 10.2: AER SIMULATOR - STATEVECTOR")
print("=" * 60)

# ============================================================================
# 1. STATEVECTOR SIMULATOR BASICS
# ============================================================================
print("\n1. STATEVECTOR SIMULATOR")
print("-" * 60)

# Create a simple circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Create simulator
simulator = AerSimulator(method='statevector')

print("Simulating with statevector method:")
print(f"Circuit:\n{qc}\n")

# Get statevector
result = simulator.run(qc, shots=1).result()
statevector = result.data(0).statevector

print(f"Statevector: {statevector}")
print(f"Shape: {statevector.shape}")

# ============================================================================
# 2. ANALYZING STATEVECTOR
# ============================================================================
print("\n2. STATEVECTOR ANALYSIS")
print("-" * 60)

# Display statevector components
print("Statevector components:")
for i, amplitude in enumerate(statevector):
    if abs(amplitude) > 1e-10:  # Only non-zero terms
        basis_state = format(i, '02b')
        prob = abs(amplitude)**2
        phase = np.angle(amplitude)
        print(f"  |{basis_state}⟩: {amplitude:.3f} (prob={prob:.3f})")

# ============================================================================
# 3. DIFFERENT QUANTUM STATES
# ============================================================================
print("\n3. DIFFERENT QUANTUM STATES")
print("-" * 60)

# State 1: Superposition
qc_super = QuantumCircuit(1)
qc_super.h(0)

result_super = simulator.run(qc_super).result()
sv_super = result_super.data(0).statevector
print(f"Superposition state: {sv_super}")

# State 2: Entangled
qc_entangle = QuantumCircuit(2)
qc_entangle.h(0)
qc_entangle.cx(0, 1)

result_entangle = simulator.run(qc_entangle).result()
sv_entangle = result_entangle.data(0).statevector
print(f"\nEntangled state (Bell): {sv_entangle}")

# State 3: GHZ
qc_ghz = QuantumCircuit(3)
qc_ghz.h(0)
qc_ghz.cx(0, 1)
qc_ghz.cx(1, 2)

result_ghz = simulator.run(qc_ghz).result()
sv_ghz = result_ghz.data(0).statevector
print(f"\nGHZ state: {sv_ghz}")

# ============================================================================
# 4. PROBABILITIES FROM STATEVECTOR
# ============================================================================
print("\n4. CALCULATING PROBABILITIES")
print("-" * 60)

qc_prob = QuantumCircuit(2)
qc_prob.ry(np.pi/4, 0)
qc_prob.ry(np.pi/3, 1)

result_prob = simulator.run(qc_prob).result()
sv_prob = result_prob.data(0).statevector

print("Measurement probabilities:")
probabilities = np.abs(sv_prob)**2

for i, prob in enumerate(probabilities):
    if prob > 1e-10:
        basis_state = format(i, '02b')
        print(f"  P(|{basis_state}⟩) = {prob:.4f}")

total_prob = np.sum(probabilities)
print(f"Total probability (should be 1): {total_prob:.6f}")

# ============================================================================
# 5. PHASE INFORMATION
# ============================================================================
print("\n5. PHASE INFORMATION")
print("-" * 60)

qc_phase = QuantumCircuit(1)
qc_phase.rx(np.pi/2, 0)

result_phase = simulator.run(qc_phase).result()
sv_phase = result_phase.data(0).statevector

print("Statevector with phases:")
for i, amplitude in enumerate(sv_phase):
    if abs(amplitude) > 1e-10:
        basis = '0' if i == 0 else '1'
        magnitude = abs(amplitude)
        phase = np.angle(amplitude)
        print(f"  |{basis}⟩: magnitude={magnitude:.3f}, phase={phase:.3f} rad")

# ============================================================================
# 6. OPTIMIZATION WITH STATEVECTOR
# ============================================================================
print("\n6. PARAMETER OPTIMIZATION")
print("-" * 60)

# Compare different rotation angles
print("State evolution with rotation:")
for angle in [0, np.pi/4, np.pi/2, 3*np.pi/4, np.pi]:
    qc_opt = QuantumCircuit(1)
    qc_opt.ry(angle, 0)
    
    result_opt = simulator.run(qc_opt).result()
    sv_opt = result_opt.data(0).statevector
    
    prob_1 = abs(sv_opt[1])**2
    print(f"  θ={angle:.3f}: P(|1⟩)={prob_1:.3f}")

# ============================================================================
# 7. EXPECTATION VALUES
# ============================================================================
print("\n7. EXPECTATION VALUES")
print("-" * 60)

qc_expect = QuantumCircuit(1)
qc_expect.ry(np.pi/3, 0)

result_expect = simulator.run(qc_expect).result()
sv_expect = result_expect.data(0).statevector

# Expectation value of Z
z_expect = abs(sv_expect[0])**2 - abs(sv_expect[1])**2
print(f"<Z> = {z_expect:.3f}")

# Expectation value of X
x_basis = (sv_expect[0] + sv_expect[1])/np.sqrt(2)
x_expect = 2*np.real(np.conj(x_basis)*sv_expect[0])
print(f"<X> ≈ {x_expect:.3f}")

# ============================================================================
# 8. PARTIAL STATEVECTORS
# ============================================================================
print("\n8. PARTIAL STATES")
print("-" * 60)

qc_partial = QuantumCircuit(2)
qc_partial.h(0)
qc_partial.x(1)

result_partial = simulator.run(qc_partial).result()
sv_partial = result_partial.data(0).statevector

print("Two-qubit statevector:")
print(sv_partial)
print("Factorizes as: H|0⟩ ⊗ |1⟩")

# ============================================================================
# 9. USING SAVE STATEVECTOR
# ============================================================================
print("\n9. SAVE STATEVECTOR INSTRUCTION")
print("-" * 60)

from qiskit.primitives import Estimator

qc_save = QuantumCircuit(2)
qc_save.h(0)
qc_save.cx(0, 1)
qc_save.save_statevector()

result_save = simulator.run(qc_save).result()
sv_saved = result_save.data(0).statevector

print(f"Saved statevector: {sv_saved}")

# ============================================================================
# 10. PRACTICAL: STATEVECTOR ANALYSIS
# ============================================================================
print("\n10. PRACTICAL: COMPLETE STATEVECTOR ANALYSIS")
print("-" * 60)

def analyze_statevector(qc, description):
    """Complete analysis of a quantum state"""
    print(f"\nAnalyzing: {description}")
    print("-" * 40)
    
    result = simulator.run(qc).result()
    sv = result.data(0).statevector
    
    # Get probabilities
    probs = np.abs(sv)**2
    
    # Find basis states with significant amplitude
    significant_states = []
    for i, prob in enumerate(probs):
        if prob > 0.001:
            significant_states.append((format(i, f'0{qc.num_qubits}b'), prob))
    
    print(f"Significant basis states:")
    for basis, prob in sorted(significant_states, key=lambda x: -x[1]):
        print(f"  |{basis}⟩: P={prob:.3f}")
    
    # Purity
    purity = np.sum(probs**2)
    print(f"Purity: {purity:.3f}")
    
    return sv

# Test different circuits
qc1 = QuantumCircuit(2)
qc1.h([0, 1])
analyze_statevector(qc1, "2-qubit superposition")

qc2 = QuantumCircuit(3)
qc2.h(0)
qc2.cx(0, 1)
qc2.cx(1, 2)
analyze_statevector(qc2, "3-qubit GHZ state")

print("\n" + "=" * 60)
print("END OF SECTION 10.2")
print("=" * 60)
