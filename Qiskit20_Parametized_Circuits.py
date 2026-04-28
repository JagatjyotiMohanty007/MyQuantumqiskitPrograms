"""Qiskit File 20: Parameterized Quantum Circuits

Module: parameterized_quantum_circuits
Description:
    This module demonstrates parameterized quantum circuits - circuits with
    unbound parameters that can be set later. Essential for variational
    quantum algorithms and quantum machine learning.

What Are Parameterized Circuits?
    
    Traditional Circuit:
        qc = QuantumCircuit(1, 1)
        qc.ry(3.14159, 0)  # Angle is fixed at creation time
        # Must rewrite circuit to change angle
    
    Parameterized Circuit:
        theta = Parameter('theta')  # Symbolic parameter
        qc = QuantumCircuit(1, 1)
        qc.ry(theta, 0)    # Angle is symbolic (not fixed)
        # Can bind different values later to same circuit
    
    Key Benefit:
        - Create circuit template once
        - Execute with different parameters
        - Avoid circuit recreation overhead
        - Essential for optimization loops

Why Parameterized Circuits Matter:
    
    Variational Quantum Algorithms:
        1. Create parameterized circuit (ansatz)
        2. Measure expected value (loss function)
        3. Adjust parameters to minimize loss
        4. Repeat steps 2-3
        - Patterns: VQE, QAOA, QNN, etc.
    
    Quantum Machine Learning:
        - Neural network-like parameter optimization
        - Classical optimizer adjusts quantum parameters
        - Measure quantum results
        - Update parameters classically
    
    Efficiency:
        - Single circuit template instead of many
        - Fast parameter swapping
        - Reduced compilation time
        - Better for hardware

Example 10A: Single Parameter
    
    Step 1: Define Parameter
        theta = Parameter('\u03b8')  # Variable name
        # LaTeX name for display
    
    Step 2: Build Circuit with Parameter
        qc = QuantumCircuit(1, 1)
        qc.h(0)
        qc.ry(theta, 0)   # Use parameter instead of value
        qc.measure(0, 0)
    
    Step 3: Check Unbound Parameters
        print(qc.parameters)  # Set of all parameters
        # Output: {Parameter instance}
        qc.num_parameters    # Count
        # Output: 1
    
    Step 4: Bind Parameter Value
        import numpy as np
        qc_bound = qc.assign_parameters({theta: np.pi / 4})
        # Creates new circuit with theta = 45 degrees
    
    Step 5: Execute Bound Circuit
        result = simulator.run(qc_bound, shots=1024).result()
        counts = result.get_counts()
    
    Multiple Bindings:
        for angle in [0, np.pi/4, np.pi/2, 3*np.pi/4]:
            qc_bound = qc.assign_parameters({theta: angle})
            result = simulator.run(qc_bound, shots=1024).result()
            # Use result in optimization

Example 10B: Parameter Sweep
    
    Scenario:
        Vary parameter and observe output
        Plot probability vs angle
    
    Implementation:
        angles = np.linspace(0, 2*np.pi, 20)  # 20 points
        probabilities = []
        
        for angle in angles:
            qc_bound = qc.assign_parameters({theta: angle})
            result = simulator.run(qc_bound, shots=2048).result()
            p1 = result.get_counts().get('1', 0) / 2048
            probabilities.append(p1)
    
    Physics Behind It:
        Ry(theta)|0⟩ = cos(theta/2)|0⟩ + sin(theta/2)|1⟩
        P(|1⟩) = sin^2(theta/2)
        
        Theoretical curve:
            P(|1⟩) = 50% when theta = π/2
            P(|1⟩) = 0% when theta = 0 or 2π
            P(|1⟩) = 100% when theta = π
    
    Plot Interpretation:
        Sine wave starting at 0
        Peak at pi/2
        Full cycle at 2*pi
        Matches theory
    
    Use Case - Rabi Oscillations:
        Real quantum hardware shows same pattern
        Used to characterize qubit parameters
        Important for calibration

Example 10C: ParameterVector for Multi-Parameter Circuits
    
    Motivation:
        Too many individual parameters to track
        Need organized way to manage multiple angles
    
    ParameterVector:
        params = ParameterVector('phi', 4)
        # Creates params[0], params[1], params[2], params[3]
    
    2-Qubit Ansatz Example:
        params = ParameterVector('phi', 4)
        
        qc = QuantumCircuit(2, 2)
        # Layer 1: Single-qubit rotations
        qc.ry(params[0], 0)  # phi[0] on qubit 0
        qc.ry(params[1], 1)  # phi[1] on qubit 1
        
        # Entangling layer
        qc.cx(0, 1)
        
        # Layer 2: Single-qubit rotations
        qc.ry(params[2], 0)  # phi[2] on qubit 0
        qc.ry(params[3], 1)  # phi[3] on qubit 1
        
        qc.measure([0, 1], [0, 1])
    
    Binding ParameterVector:
        angles = [np.pi/3, np.pi/6, np.pi/4, np.pi/2]
        qc_bound = qc.assign_parameters(dict(zip(params, angles)))
        # matches params[i] with angles[i]
    
    Why ParameterVector Useful:
        - Indexed access: params[i]
        - Easy looping: for i in range(len(params))
        - Clear intent: "4 parameters"
        - Scalable: can generate with len()
        - Better than separate Variable('p0'),('p1'),...

Variational Quantum Eigensolver (VQE) Pattern:
    
    Goal: Find lowest eigenvalue of Hamiltonian H
    
    Algorithm:
        1. Prepare ansatz with parameters (theta1, theta2, ...)
        2. Measure <H> (expected value)
        3. Adjust parameters to minimize <H>
        4. Repeat 2-3 until convergence
    
    Implementation Outline:
        def ansatz(theta):
            qc = QuantumCircuit(1)
            qc.ry(theta, 0)
            return qc
        
        def expected_h(theta):
            qc = ansatz(theta)
            qc.save_statevector()
            sv = sim.run(qc).result().get_statevector()
            # Compute <H> from statevector
            return expectation_value
        
        from scipy.optimize import minimize
        result = minimize(expected_h, x0=0.5)
        optimal_theta = result.x

Quantum Approximate Optimization Algorithm (QAOA):
    
    Pattern:
        params = ParameterVector('theta', 2*p)  # p layers
        
        for layer in range(p):
            # Problem Hamiltonian
            qc.rzz(params[2*layer], 0, 1)
            # Mixing Hamiltonian
            qc.rx(params[2*layer+1], 0)
            qc.rx(params[2*layer+1], 1)
        
        # Measure and compute objective
        # Classical optimizer tunes parameters

Circuit Evolution:
    
    Time Evolution with Parameters:
        t = Parameter('t')  # Time parameter
        
        # Simulate time evolution of Hamiltonian
        qc.ry(t * coupling, 0)  # Angle proportional to time
    
    Use Case:
        - Adiabatic quantum computing
        - Quantum simulations
        - Parameter study

Parameter Binding Options:
    
    Method 1: Dictionary
        {theta: 0.5, phi: 1.5}
    
    Method 2: List (if params are ParameterVector)
        [0.5, 1.5]  # Order must match
    
    Method 3: assign_parameters() with dict
        qc.assign_parameters({'theta': 0.5})
    
    Method 4: Broadcast (bind multiple times)
        param_sets = [[0.5, 1.5], [0.6, 1.4], ...]
        for params in param_sets:
            qc_bound = qc.assign_parameters(params)

Advanced: Partial Binding
    
    Scenario:
        Circuit has 4 parameters
        Only want to bind 2, leave others free
    
    Syntax:
        qc2 = qc.assign_parameters({theta: 0.5})  # phi still free
        print(qc2.parameters)  # {phi}
    
    Use Case:
        - Hierarchical optimization
        - Subset parameter optimization
        - Circuit composition

Performance Considerations:
    
    Parameter Binding Speed:
        - Binding is fast (<1 ms)
        - No circuit reconstruction
        - Can bind thousands of times
    
    Optimization Choice:
        - COBYLA: good for noisy systems
        - SLSQP: faster local optimization
        - Nesterov: works well for smooth landscapes
        - Genetic algorithms: global optimization
    
    Circuit Depth Impact:
        - Deeper circuits: longer execution time
        - Longer execution: more noise errors
        - Parameter count strategy needed
        - Balance expressivity vs noise

Parameterization Best Practices:
    
    1. Start small:
       - Fewer parameters for testing
       - Scale up if needed
    
    2. Use meaningful names:
       - theta, phi, gamma (physics convention)
       - or problem-specific names
    
    3. Initialize carefully:
       - Random: exploration
       - Zero: conservative start
       - Domain-specific: heuristic
    
    4. Monitor convergence:
       - Plot loss vs iteration
       - Check for barren plateaus
       - Adjust learning rate if needed
    
    5. Validate results:
       - Compare classical vs quantum
       - Check against known answers
       - Verify physical constraints

Common Pitfall: Barren Plateaus
    
    Problem:
        - Gradient becomes zero everywhere
        - Optimizer cannot improve
        - Circuit too deep or random
    
    Solutions:
        - Reduce circuit depth
        - Use structured ansatz
        - Better initialization
        - Problem-adapted parameters

Requirements:
    - pip install qiskit qiskit-aer matplotlib
    - Optional: scipy (for optimization)

Usage:
    python Qiskit20_Parametized_Circuits.py

Output:
    - Unbound circuit (10A)
    - Parameter bounds with different values
    - Sweep results (10B)
    - Multi-parameter circuit and bound execution (10C)

Key Takeaways:
    - Parameterized circuits are templates
    - Enable variational quantum algorithms
    - Single circuit, many executions
    - Essential for quantum machine learning
    - Parameter binding is fast and efficient
    - Foundation for optimization-based quantum computing
    - Bridge between classical and quantum computing
"""

from qiskit import QuantumCircuit  # Import QuantumCircuit for building circuits
from qiskit.circuit import Parameter, ParameterVector  # Import Parameter classes for symbolic parameters
from qiskit_aer import AerSimulator  # Import classical simulator
import numpy as np  # Import NumPy for numerical operations (arrays, linspace, etc.)
import matplotlib.pyplot as plt  # Import matplotlib for plotting (for potential use)
 
# ════════════════════════════════════════════════════════════════════════════
# Initialize simulator
# - AerSimulator: classical simulator for quantum circuits
# - Used for all parametric circuit demonstrations
# ════════════════════════════════════════════════════════════════════════════
sim = AerSimulator()
 
# ── 10A: Single Parameter ────────────────────────────────────────────────
# PURPOSE:
#   Demonstrate creating a symbolic parameter and binding it to specific values
#   Show how to reuse parameterized circuits with different input values
#   Introduce basic parameter workflow
# ─────────────────────────────────────────────────────────────────────────
theta = Parameter('θ')  # Create a symbolic parameter named 'θ' (Greek letter theta)
                        # - Parameter: represents an unknown value to be determined later
                        # - Unlike classical variables, NOT assigned a specific value yet
                        # - Can be used in circuit gates as placeholders
 
qc = QuantumCircuit(1, 1)  # Create 1-qubit circuit
qc.h(0)  # Apply Hadamard to qubit 0
         # - Creates superposition: (|0⟩ + |1⟩)/√2
qc.ry(theta, 0)  # Apply Ry gate with angle θ (PARAMETER - not yet bound)
                 # - Ry(θ)|0⟩ = cos(θ/2)|0⟩ + sin(θ/2)|1⟩
                 # - The angle θ is variable: circuit is a TEMPLATE
qc.measure(0, 0)  # Measure qubit 0
                  # - Will measure after parameters are bound
 
print("=== 10A: Parameterized Circuit (before binding) ===")
print(qc.draw(output='text'))  # Draw circuit showing symbolic θ parameter
print(f"  Unbound parameters: {qc.parameters}")  # Print unbound parameters
                                                 # - Should show: {θ}
 
# ── Bind θ = π/4 and run ─────────────────────────────────────────────────
qc_bound = qc.assign_parameters({theta: np.pi / 4})  # Assign θ ← π/4 (45 degrees)
                                                     # - assign_parameters(): binds symbolic parameters to values
                                                     # - {theta: np.pi/4}: dictionary mapping Parameter → value
                                                     # - np.pi: NumPy's π constant ≈ 3.14159
                                                     # - np.pi / 4: convert to 45 degrees
counts = sim.run(qc_bound, shots=1024).result().get_counts()  # Execute circuit 1024 times
                                                              # - Now that circuit is fully bound, can execute
                                                              # - get_counts(): returns measurement statistics
print(f"\n  θ = π/4  →  {counts}")  # Print measurement results
                                  # - Will show distribution of |0⟩ and |1⟩ measurements
                                  # - Depends on probability formula: P(1) = sin²(θ/2)
 
# ── 10B: Sweep parameter over many angles ────────────────────────────────
# PURPOSE:
#   Demonstrate parameter sweeping: bind parameter to multiple values
#   Plot how measurement probability changes with parameter value
#   Foundation for numerical optimization in variational quantum algorithms
# ─────────────────────────────────────────────────────────────────────────
print("\n=== 10B: Parameter Sweep — P(|1⟩) vs Ry angle ===")
angles = np.linspace(0, 2 * np.pi, 20)  # Create array of 20 evenly spaced angles
                                        # - np.linspace(start, stop, num_points)
                                        # - Range: 0 to 2π (full rotation)
                                        # - 20 points: roughly 9.4° apart (0.1645 radians)
p1_values = []  # List to store P(|1⟩) probabilities for each angle
for angle in angles:  # Loop through each test angle
    bound = qc.assign_parameters({theta: float(angle)})  # Assign θ ← current angle
                                                         # - float(angle): convert NumPy scalar to Python float
    counts = sim.run(bound, shots=2048).result().get_counts()  # Run 2048 shots
                                                               # - Larger sample size (vs 10A's 1024)
                                                               # - Better statistics for interpolation/plotting
    p1 = counts.get('1', 0) / 2048  # Calculate probability of measuring |1⟩
                                    # - counts.get('1', 0): number of times measured '1' (default 0 if missing)
                                    # - / 2048: convert to probability (0.0 to 1.0 scale)
    p1_values.append(p1)  # Store probability for later analysis/plotting
    print(f"  θ = {angle:.2f} rad  → P(|1⟩) = {p1:.3f}")  # Print angle and corresponding probability
                                                         # - {angle:.2f}: format angle to 2 decimals
                                                         # - {p1:.3f}: format probability to 3 decimals
 
# ── 10C: ParameterVector for multi-qubit variational circuit ──────────────
# PURPOSE:
#   Demonstrate multi-parameter circuits using ParameterVector
#   Build a simple variational quantum circuit (ansatz)
#   Show how multiple parameters can be managed and optimized
# ─────────────────────────────────────────────────────────────────────────
print("\n=== 10C: ParameterVector – 2-qubit Ansatz ===")
params = ParameterVector('φ', 4)  # Create vector of 4 parameters: φ[0], φ[1], φ[2], φ[3]
                                  # - ParameterVector: convenient for managing multiple parameters
                                  # - 'φ' (Greek letter phi): naming convention
                                  # - 4: number of parameters in vector
 
qc2 = QuantumCircuit(2, 2)  # Create 2-qubit circuit for the ansatz
# ── First layer: single-qubit rotations ──────────────────────────────────
qc2.ry(params[0], 0)  # Layer 1: Ry gate on qubit 0 with parameter φ[0]
                      # - This is the first variational parameter
                      # - Varies rotation angle on qubit 0
qc2.ry(params[1], 1)  # Layer 1: Ry gate on qubit 1 with parameter φ[1]
                      # - Independent rotation on qubit 1
                      # - Now both qubits can rotate independently
# ── Entangling layer ────────────────────────────────────────────────────
qc2.cx(0, 1)  # CNOT: creates entanglement between qubits
              # - Couples the two qubits together
              # - Creates correlations in measurement outcomes
# ── Second layer: single-qubit rotations ────────────────────────────────
qc2.ry(params[2], 0)  # Layer 2: Ry gate on qubit 0 with parameter φ[2]
                      # - Second rotation on qubit 0
                      # - Allows more expressive circuits (deeper ansatz)
qc2.ry(params[3], 1)  # Layer 2: Ry gate on qubit 1 with parameter φ[3]
                      # - Second rotation on qubit 1
qc2.measure([0, 1], [0, 1])  # Measure both qubits
                             # - Collapse the final quantum state to classical bits
 
print(qc2.draw(output='text'))  # Draw circuit structure with symbolic parameters
 
# ── Bind all parameters with a specific set of angles ──────────────────
angle_values = [np.pi/3, np.pi/6, np.pi/4, np.pi/2]  # Set specific angle values
                                                     # - π/3 ≈ 1.047 rad (60°) → params[0]
                                                     # - π/6 ≈ 0.524 rad (30°) → params[1]
                                                     # - π/4 ≈ 0.785 rad (45°) → params[2]
                                                     # - π/2 ≈ 1.571 rad (90°) → params[3]
qc2_bound = qc2.assign_parameters(dict(zip(params, angle_values)))  # Bind all parameters
                                                                    # - zip(params, angle_values): pair each param with value
                                                                    # - dict(...): create dictionary {param: value, ...}
                                                                    # - assign_parameters(): substitute symbolic params with values
counts2 = sim.run(qc2_bound, shots=1024).result().get_counts()  # Execute bound circuit 1024 times
                                                                # - Circuit is now fully concrete (no more parameters)
                                                                # - Can measure and get statistical results
print(f"\n  Bound with {[round(a,3) for a in angle_values]}")  # Print angle values used
                                                              # - [round(a,3) for a in angle_values]: format angles
                                                              # - List comprehension: process each angle
print(f"  Results: {counts2}")  # Print measurement outcome statistics
                               # - Shows distribution of 2-qubit states: 00, 01, 10, 11
                               # - Each affected by the 4 chosen angle parameters