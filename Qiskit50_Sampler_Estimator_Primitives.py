"""
Section 10: Quantum Circuits and 4 Simulators/Primitives
File 50: Sampler and Estimator Primitives
Author: Qiskit Learning Path
Description: Modern Qiskit primitives for circuit execution and measurement.
"""

from qiskit import QuantumCircuit
from qiskit.circuit import Parameter, ParameterVector
from qiskit_aer.primitives import Sampler, Estimator
from qiskit.primitives import BackendSampler, BackendEstimator
from qiskit_aer import AerSimulator
from qiskit.quantum_info import SparsePauliOp
import numpy as np

print("=" * 60)
print("SECTION 10.4: SAMPLER & ESTIMATOR PRIMITIVES")
print("=" * 60)

# ============================================================================
# 1. SAMPLER PRIMITIVE BASICS
# ============================================================================
print("\n1. SAMPLER PRIMITIVE BASICS")
print("-" * 60)

# Create a simple circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
qc.measure_all()

# Use Sampler primitive
sampler = Sampler()

print("Using Sampler primitive:")
print(f"Circuit:\n{qc}\n")

job = sampler.run(qc, shots=1000)
result = job.result()

# Get quasi-distribution (probability distribution)
quasi_dist = result.quasi_dists[0]
print(f"Quasi-distribution: {quasi_dist}")

# Get measurement counts
print("\nMeasurement outcomes:")
for bitstring, prob in sorted(quasi_dist.items()):
    print(f"  {bitstring}: {prob:.3f}")

# ============================================================================
# 2. MULTIPLE CIRCUITS WITH SAMPLER
# ============================================================================
print("\n2. MULTIPLE CIRCUITS")
print("-" * 60)

# Create multiple circuits
circuits = []

# Circuit 1: Equal superposition
qc1 = QuantumCircuit(2)
qc1.h([0, 1])
qc1.measure_all()
circuits.append(qc1)

# Circuit 2: Bell state
qc2 = QuantumCircuit(2)
qc2.h(0)
qc2.cx(0, 1)
qc2.measure_all()
circuits.append(qc2)

# Circuit 3: GHZ-like (extended)
qc3 = QuantumCircuit(3)
qc3.h(0)
qc3.cx(0, 1)
qc3.cx(1, 2)
qc3.measure_all()
circuits.append(qc3)

print("Running 3 different circuits with Sampler:")

sampler = Sampler()
job = sampler.run(circuits, shots=500)
results = job.result()

for i, quasi_dist in enumerate(results.quasi_dists):
    print(f"\nCircuit {i+1}:")
    for bitstring, prob in sorted(quasi_dist.items()):
        count = round(prob * 500)
        print(f"  {bitstring}: prob={prob:.3f}, count={count}")

# ============================================================================
# 3. PARAMETRIZED CIRCUITS WITH SAMPLER
# ============================================================================
print("\n3. PARAMETRIZED CIRCUITS")
print("-" * 60)

# Create parametrized circuit
theta = Parameter('θ')

qc_param = QuantumCircuit(1)
qc_param.ry(theta, 0)
qc_param.measure_all()

print(f"Parametrized circuit:\n{qc_param}\n")

# Create parameter bindings
param_values = [0, np.pi/4, np.pi/2, 3*np.pi/4, np.pi]

print("Sampling with different parameter values:")

sampler = Sampler()
circuits_with_params = [qc_param for _ in param_values]

job = sampler.run(circuits_with_params, parameter_binds=[
    [{theta: val}] for val in param_values
], shots=500)

results = job.result()

for i, (value, quasi_dist) in enumerate(zip(param_values, results.quasi_dists)):
    prob_1 = quasi_dist.get('1', 0)
    print(f"  θ={value:.3f}: P(1)={prob_1:.3f}")

# ============================================================================
# 4. ESTIMATOR PRIMITIVE BASICS
# ============================================================================
print("\n4. ESTIMATOR PRIMITIVE BASICS")
print("-" * 60)

# Create circuit (without measurements for estimator)
qc_est = QuantumCircuit(2)
qc_est.h(0)
qc_est.cx(0, 1)

# Define observable to measure
observable = SparsePauliOp.from_list([
    ("ZZ", 1.0),
    ("IX", -0.5),
])

print(f"Observable: {observable}\n")

# Use Estimator
estimator = Estimator()

job = estimator.run([qc_est], [observable], shots=1000)
result = job.result()

expectation_value = result.values[0]
print(f"<Observable> = {expectation_value:.4f}")

# ============================================================================
# 5. MULTIPLE OBSERVABLES
# ============================================================================
print("\n5. MULTIPLE OBSERVABLES")
print("-" * 60)

qc_bell = QuantumCircuit(2)
qc_bell.h(0)
qc_bell.cx(0, 1)

# Define observables
obs_z = SparsePauliOp.from_list([("ZZ", 1.0)])
obs_x = SparsePauliOp.from_list([("XX", 1.0)])
obs_y = SparsePauliOp.from_list([("YY", 1.0)])

observables = [obs_z, obs_x, obs_y]

print("Computing expectation values of different observables:")
print(f"Bell state: H|0⟩ ⊗ CX ⊗ |1⟩\n")

estimator = Estimator()
job = estimator.run([qc_bell]*3, observables, shots=1000)
result = job.result()

obs_names = ["ZZ", "XX", "YY"]
for name, value in zip(obs_names, result.values):
    print(f"  <{name}> = {value:.4f}")

# ============================================================================
# 6. PARAMETRIZED CIRCUITS WITH ESTIMATOR
# ============================================================================
print("\n6. PARAMETRIZED CIRCUITS WITH ESTIMATOR")
print("-" * 60)

# Parametrized circuit
theta = Parameter('θ')
qc_param_est = QuantumCircuit(1)
qc_param_est.ry(theta, 0)

# Observable
obs_z_single = SparsePauliOp.from_list([("Z", 1.0)])

# Parameter values
param_values = np.linspace(0, 2*np.pi, 9)

print("Estimating <Z> with varying RY(θ):")

estimator = Estimator()
circuits = [qc_param_est for _ in param_values]
observables = [obs_z_single for _ in param_values]

job = estimator.run(
    circuits,
    observables,
    parameter_binds=[{theta: val} for val in param_values],
    shots=1000
)
result = job.result()

for angle, value in zip(param_values, result.values):
    theoretical = np.cos(angle)
    print(f"  θ={angle:.3f}: <Z>={value:.4f} (theory={theoretical:.4f})")

# ============================================================================
# 7. VARIANCE AND ERROR ESTIMATION
# ============================================================================
print("\n7. VARIANCE AND METADATA")
print("-" * 60)

qc_var = QuantumCircuit(1)
qc_var.h(0)

obs_x = SparsePauliOp.from_list([("X", 1.0)])
obs_xx = SparsePauliOp.from_list([("X", 2.0)])

estimator = Estimator()

print("Computing observables for H|0⟩:")

# Get expectation value
job = estimator.run([qc_var], [obs_x], shots=1000)
result = job.result()

print(f"  <X> = {result.values[0]:.4f}")

# For higher moments
job2 = estimator.run([qc_var], [obs_xx], shots=1000)
result2 = job2.result()

print(f"  <X²> = {result2.values[0]:.4f}")

# Variance = <X²> - <X>²
variance = result2.values[0] - result.values[0]**2
print(f"  Var(X) = {variance:.4f}")

# ============================================================================
# 8. COMBINED SAMPLER AND ESTIMATOR WORKFLOW
# ============================================================================
print("\n8. COMBINED WORKFLOW")
print("-" * 60)

# VQE-like workflow
print("VQE-like optimization workflow:")

theta = Parameter('θ')

# Ansatz circuit
qc_ansatz = QuantumCircuit(2)
qc_ansatz.ry(theta, 0)
qc_ansatz.cx(0, 1)

# Observable (Hamiltonian)
hamiltonian = SparsePauliOp.from_list([
    ("ZZ", 1.0),
    ("XX", -0.5),
    ("YY", -0.5),
])

# Test multiple angles
angles = np.linspace(0, 2*np.pi, 5)

print("Energy landscape:")
estimator = Estimator()
circuits = [qc_ansatz for _ in angles]
observables = [hamiltonian for _ in angles]

job = estimator.run(
    circuits,
    observables,
    parameter_binds=[{theta: angle} for angle in angles],
    shots=500
)
results = job.result()

for angle, energy in zip(angles, results.values):
    print(f"  θ={angle:.3f}: E={energy:.4f}")

# ============================================================================
# 9. ADVANCED: DUAL MODE CIRCUITS
# ============================================================================
print("\n9. MEASUREMENT BASIS SELECTION")
print("-" * 60)

def measure_in_basis(circuit, basis='Z', shots=1000):
    """Measure in different bases using Sampler"""
    qc = circuit.copy()
    
    if basis == 'X':
        qc.h(range(qc.num_qubits))  # Change to X basis
    elif basis == 'Y':
        qc.sdg(range(qc.num_qubits))  # S†
        qc.h(range(qc.num_qubits))  # H
    
    qc.measure_all()
    
    sampler = Sampler()
    job = sampler.run(qc, shots=shots)
    return job.result().quasi_dists[0]

# Prepare state
qc_state = QuantumCircuit(1)
qc_state.ry(np.pi/4, 0)

print("Measuring RY(π/4)|0⟩ in different bases:")

for basis in ['Z', 'X', 'Y']:
    dist = measure_in_basis(qc_state, basis, shots=2000)
    prob_0 = dist.get('0', 0)
    prob_1 = dist.get('1', 0)
    print(f"  {basis}-basis: P(0)={prob_0:.3f}, P(1)={prob_1:.3f}")

# ============================================================================
# 10. PRACTICAL: COMPLETE VARIATIONAL ALGORITHM
# ============================================================================
print("\n10. PRACTICAL: VARIATIONAL WORKFLOW")
print("-" * 60)

from scipy.optimize import minimize

def complete_vqe_step(theta_val, shots=256):
    """Single VQE step"""
    theta = Parameter('θ')
    
    # Ansatz
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.ry(theta, 0)
    qc.cx(0, 1)
    
    # Hamiltonian
    H = SparsePauliOp.from_list([
        ("ZZ", 1.0),
        ("XX", -0.3),
    ])
    
    # Estimate energy
    estimator = Estimator()
    job = estimator.run([qc], [H], parameter_binds=[{theta: theta_val}], shots=shots)
    
    return job.result().values[0]

print("Running optimization steps:")

# Optimize
initial_theta = 0.5
angles_tried = []
energies = []

for i in range(5):
    angle = initial_theta + i * 0.2
    energy = complete_vqe_step(angle, shots=256)
    angles_tried.append(angle)
    energies.append(energy)
    print(f"  Step {i}: θ={angle:.3f}, E={energy:.4f}")

min_idx = np.argmin(energies)
print(f"\nLowest energy: E={energies[min_idx]:.4f} at θ={angles_tried[min_idx]:.3f}")

print("\n" + "=" * 60)
print("END OF SECTION 10.4")
print("=" * 60)
