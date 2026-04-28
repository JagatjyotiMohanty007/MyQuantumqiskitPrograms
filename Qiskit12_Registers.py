"""Qiskit File 12: Quantum and Classical Registers

Module: quantum_registers
Description:
    This module teaches how to create and use named quantum and classical registers.
    Named registers make circuits more organized and easier to understand.

What Are Registers?
    
    Quantum Register (QuantumRegister):
        - Collection of qubits grouped together
        - Give them a name to identify their role
        - Reduces confusion in multi-qubit circuits
        - Each qubit accessible by index: qr[0], qr[1], etc.
    
    Classical Register (ClassicalRegister):
        - Collection of classical bits for measurement results
        - Store outcomes of quantum measurements
        - Each bit accessible by index: cr[0], cr[1], etc.

Example A: Named Registers (Basic)
    
    qr = QuantumRegister(2, name='q')
        - Create 2 qubits named collectively 'q'
        - Access as qr[0] and qr[1]
    
    cr = ClassicalRegister(2, name='c')
        - Create 2 classical bits named collectively 'c'
        - Access as cr[0] and cr[1]
    
    qc = QuantumCircuit(qr, cr)
        - Combine registers into single circuit
        - qubits and classical bits managed together

Example B: Multiple Register Groups
    
    Purpose: Label qubits by their role
        data_qr = QuantumRegister(2, 'data')   # Data qubits
        anc_qr = QuantumRegister(1, 'ancilla') # Ancilla (helper) qubit
        out_cr = ClassicalRegister(2, 'out')   # Output classical bits
    
    Benefits:
        - Circuit diagram shows register names
        - Code is self-documenting
        - Easy to track which qubit does what
        - Scales to large circuits

Register Naming Best Practices:
    
    1. Use descriptive names:
       - Good: 'data', 'ancilla', 'syndrome'
       - Bad: 'q1', 'x', 'temp'
    
    2. Be consistent:
       - All registers same naming convention
       - Names reflect purpose, not position
    
    3. Keep names short:
       - Still readable in circuit diagrams
       - Quick to type in code

Using Named Registers:
    
    Gate Application:
        qc.h(qr[0])         # Apply H gate to qubit 0 of register 'q'
        qc.cx(qr[0], qr[1]) # CNOT: qr[0] control, qr[1] target
    
    Measurement:
        qc.measure(qr[0], cr[0])   # Measure qr[0] into cr[0]
        qc.measure(qr[1], cr[1])   # Measure qr[1] into cr[1]
    
    Multiple Operations:
        for i in range(2):
            qc.h(qr[i])             # Apply H to all qubits in register

Circuit Visualization:
    
    With named registers, output shows:
        q_0: ┌───────┐
        q_1: │ (叶旭) │
        c_0: │ (♾) │
        c_1: └───────┛
    
    Without names (generic):
        q_0: ┌───────┐
        q_1: │ (叶断) │
        c_0: │ (♾) │
        c_1: └───────┛

Why Use Named Registers?
    
    1. Clarity: Circuit purpose obvious from names
    2. Debugging: Easier to track what each register is for
    3. Scalability: Complex circuits become manageable
    4. Documentation: Code is self-explanatory
    5. Team Communication: Others understand circuit faster

Advanced: Quantum Circuits with Multiple Roles
    
    Typical structure for error correction:
        physical_qr = QuantumRegister(9)      # 9 physical qubits
        syndrome_qr = QuantumRegister(8)      # 8 syndrome qubits
        ancilla_qr = QuantumRegister(2)       # 2 ancilla qubits
        measure_cr = ClassicalRegister(9)     # 9 measurement bits
        syndrome_cr = ClassicalRegister(8)    # 8 syndrome measurement bits
    
    Each register has specific purpose
    Circuit code clearly shows roles

Requirements:
    - pip install qiskit qiskit-aer

Usage:
    python Qiskit12_Registers.py

Key Takeaways:
    - Named registers make code readable
    - Multiple register groups organize complex circuits
    - Register names reflect qubit roles
    - Best practice for professional quantum code
"""

# Import quantum register and circuit classes
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
# Import simulator for executing circuits
from qiskit_aer import AerSimulator
 
# ══ Example A: Named registers (2 qubits, 2 classical bits) ═══════════────
# Create QuantumRegister with 2 qubits
# - Parameter 1: number of qubits (2)
# - Parameter 2 (name): optional name for register ('q')
# - Named registers make code more readable and self-documenting
qr = QuantumRegister(2, name='q')

# Create ClassicalRegister with 2 classical bits
# - Parameter 1: number of classical bits (2)
# - Parameter 2 (name): optional name for register ('c')
# - Used to store measurement results
cr = ClassicalRegister(2, name='c')

# Combine quantum and classical registers into circuit
# - Both registers now part of same circuit
# - Can apply gates to qubits and measurements to classical bits
qc = QuantumCircuit(qr, cr)
 
# Apply Hadamard gate to qubit 0 of the quantum register
# - qr[0] selects first qubit from named register 'q'
# - Creates superposition on qubit 0
qc.h(qr[0])

# Apply Pauli-X gate (NOT gate / bit flip) to qubit 1
# - qr[1] selects second qubit from register
# - Flips qubit from |0⟩ to |1⟩ (deterministic operation)
qc.x(qr[1])
 
# Measure qubit 0 into classical bit 0
# - qr[0]: source qubit (quantum)
# - cr[0]: destination classical bit (classical)
# - Collapses qubit to deterministic state stored in classical bit
qc.measure(qr[0], cr[0])

# Measure qubit 1 into classical bit 1
# - Uses named register indices for clarity
qc.measure(qr[1], cr[1])
 
# Print circuit diagram visualization
print("=== Circuit with Named Registers ===")
# draw() returns circuit as ASCII text for visual inspection
print(qc.draw(output='text'))
 
# ══ Example B: Multiple named register groups ═══════════════════════════
# Useful when qubits have different roles (data vs helper/ancilla)

# Create data qubit register
# - 2 qubits dedicated to data
# - Named 'data' to clarify purpose
data_qr  = QuantumRegister(2, 'data')

# Create ancilla qubit register
# - 1 ancilla (helper) qubit for algorithms/error correction
# - Named 'ancilla' to indicate auxiliary role
anc_qr   = QuantumRegister(1, 'ancilla')

# Create classical output register
# - 2 classical bits for storing measurement results
# - Named 'out' for clarity
out_cr   = ClassicalRegister(2, 'out')
 
# Create circuit combining all three registers
# - Accepts multiple registers as arguments
# - Circuit now has 3 quantum and 2 classical registers
qc2 = QuantumCircuit(data_qr, anc_qr, out_cr)

# Apply Hadamard to first data qubit
# - data_qr[0] is first qubit from data register
# - Creates superposition on data qubit
qc2.h(data_qr[0])

# Apply CNOT gate to entangle data qubits
# - data_qr[0]: control qubit
# - data_qr[1]: target qubit
# - Creates entanglement between data qubits
# - Ancilla qubit remains unused (good for demonstrating modularity)
qc2.cx(data_qr[0], data_qr[1])

# Measure first data qubit into output classical bit
# - data_qr[0]: source quantum qubit
# - out_cr[0]: destination classical bit
qc2.measure(data_qr[0], out_cr[0])

# Measure second data qubit into output classical bit
# - data_qr[1]: source quantum qubit
# - out_cr[1]: destination classical bit
qc2.measure(data_qr[1], out_cr[1])
 
# Print second circuit visualizations
print("\n=== Circuit with Multiple Register Groups ===")
# Shows how named registers appear in circuit diagram
print(qc2.draw(output='text'))
 
# ══ Simulate Example A ════════════════════════════════════════════════════
# Create simulator for executing circuits
sim = AerSimulator()

# Run circuit qc (Example A) on simulator
# - qc: the first example circuit with named registers
# - shots=512: run circuit 512 times for statistics
# Returns Results object when called with .result()
result = sim.run(qc, shots=512).result()

# Print results header
print("\n=== Example A Results (512 shots) ===")

# Get and print measurement counts
# Shows how many times each measurement outcome observed
# Example: {'00': 256, '11': 256} for entangled state
print(result.get_counts())