@echo off
echo ============================================
echo  Quantum Workspace Setup - Windows
echo ============================================
echo.

REM ── Create master workspace folder ──────────
mkdir quantum-workspace
cd quantum-workspace

REM ════════════════════════════════════════════
echo [1/7] Setting up Azure Quantum...
echo ════════════════════════════════════════════
mkdir azure-quantum
cd azure-quantum
python -m venv .venv
call .venv\Scripts\activate

REM Create sample Q# file
(
echo namespace HelloAzureQuantum {
echo     open Microsoft.Quantum.Intrinsic;
echo     open Microsoft.Quantum.Measurement;
echo.
echo     @EntryPoint^(^)
echo     operation HelloQuantumWorld^(^) : Result {
echo         // Hello from Azure Quantum!
echo         use q = Qubit^(^);
echo         H^(q^);
echo         let result = MResetZ^(q^);
echo         Message^($"Hello Quantum World from Azure! Result: {result}"^);
echo         return result;
echo     }
echo }
) > hello_azure.qs

pip install azure-quantum qsharp "qdk[jupyter]" ipykernel jupyterlab --quiet
call deactivate
cd ..
echo [1/7] Azure Quantum DONE.
echo.

REM ════════════════════════════════════════════
echo [2/7] Setting up IBM Qiskit...
echo ════════════════════════════════════════════
mkdir ibm-qiskit
cd ibm-qiskit
python -m venv .venv
call .venv\Scripts\activate

REM Create sample Python file
(
echo # ============================================
echo # Hello Quantum World - IBM Qiskit
echo # Install : pip install qiskit qiskit-aer
echo # ============================================
echo.
echo # pip install qiskit qiskit-aer
echo.
echo from qiskit import QuantumCircuit
echo from qiskit_aer import AerSimulator
echo.
echo # Create a 2-qubit Bell State circuit
echo qc = QuantumCircuit^(2, 2^)
echo qc.h^(0^)            # Hadamard gate on qubit 0
echo qc.cx^(0, 1^)         # CNOT gate
echo qc.measure^([0, 1], [0, 1]^)
echo.
echo print^("Hello Quantum World from IBM Qiskit!"^)
echo print^("Circuit:"^)
echo print^(qc.draw^(^)^)
echo.
echo # Run on local Aer simulator
echo sim = AerSimulator^(^)
echo result = sim.run^(qc, shots=1024^).result^(^)
echo counts = result.get_counts^(^)
echo print^(f"Measurement Results: {counts}"^)
) > hello_qiskit.py

pip install qiskit qiskit-aer qiskit-ibm-runtime ipykernel jupyterlab --quiet
call deactivate
cd ..
echo [2/7] IBM Qiskit DONE.
echo.

REM ════════════════════════════════════════════
echo [3/7] Setting up Google Cirq...
echo ════════════════════════════════════════════
mkdir google-cirq
cd google-cirq
python -m venv .venv
call .venv\Scripts\activate

REM Create sample Python file
(
echo # ============================================
echo # Hello Quantum World - Google Cirq
echo # Install : pip install cirq
echo # ============================================
echo.
echo # pip install cirq
echo.
echo import cirq
echo.
echo print^("Hello Quantum World from Google Cirq!"^)
echo.
echo # Create two qubits
echo q0, q1 = cirq.LineQubit.range^(2^)
echo.
echo # Build a Bell State circuit
echo circuit = cirq.Circuit^(
echo     cirq.H^(q0^),                        # Hadamard on qubit 0
echo     cirq.CNOT^(q0, q1^),                 # CNOT gate
echo     cirq.measure^(q0, q1, key='result'^) # Measure both
echo ^)
echo.
echo print^("Circuit:"^)
echo print^(circuit^)
echo.
echo # Simulate
echo sim = cirq.Simulator^(^)
echo result = sim.run^(circuit, repetitions=1024^)
echo print^(f"Measurement Results: {result}"^)
) > hello_cirq.py

pip install cirq cirq-google ipykernel jupyterlab --quiet
call deactivate
cd ..
echo [3/7] Google Cirq DONE.
echo.

REM ════════════════════════════════════════════
echo [4/7] Setting up AWS Braket...
echo ════════════════════════════════════════════
mkdir aws-braket
cd aws-braket
python -m venv .venv
call .venv\Scripts\activate

REM Create sample Python file
(
echo # ============================================
echo # Hello Quantum World - AWS Braket
echo # Install : pip install amazon-braket-sdk
echo # ============================================
echo.
echo # pip install amazon-braket-sdk
echo.
echo from braket.circuits import Circuit
echo from braket.devices import LocalSimulator
echo.
echo print^("Hello Quantum World from AWS Braket!"^)
echo.
echo # Build a Bell State circuit
echo circ = Circuit^(^)
echo circ.h^(0^)             # Hadamard gate on qubit 0
echo circ.cnot^(0, 1^)       # CNOT gate
echo.
echo print^("Circuit:"^)
echo print^(circ^)
echo.
echo # Run on local simulator ^(free - no AWS charges^)
echo device = LocalSimulator^(^)
echo result = device.run^(circ, shots=1024^).result^(^)
echo print^(f"Measurement Counts: {result.measurement_counts}"^)
echo.
echo # NOTE: To run on real AWS hardware, replace LocalSimulator^(^) with:
echo # from braket.aws import AwsDevice
echo # device = AwsDevice^("arn:aws:braket:::device/quantum-simulator/amazon/sv1"^)
) > hello_braket.py

pip install amazon-braket-sdk ipykernel jupyterlab --quiet
call deactivate
cd ..
echo [4/7] AWS Braket DONE.
echo.

REM ════════════════════════════════════════════
echo [5/7] Setting up OpenQASM...
echo ════════════════════════════════════════════
mkdir openqasm
cd openqasm
python -m venv .venv
call .venv\Scripts\activate

REM Create sample QASM file
(
echo // ============================================
echo // Hello Quantum World - OpenQASM 3.0
echo // Runner  : run_qasm.py
echo // Requires: pip install qiskit qiskit-aer
echo // ============================================
echo.
echo OPENQASM 3.0;
echo include "stdgates.inc";
echo.
echo // Declare 2 qubits and 2 classical bits
echo qubit[2] q;
echo bit[2]   c;
echo.
echo // Build a Bell State
echo h  q[0];        // Hadamard gate - puts qubit 0 into superposition
echo cx q[0], q[1];  // CNOT gate    - entangles qubit 0 and qubit 1
echo.
echo // Measure
echo c = measure q;
echo.
echo // Expected results: 00 or 11 with ~50%% probability each
) > hello_quantum.qasm

REM Create Python runner for the QASM file
(
echo # ============================================
echo # OpenQASM Runner - loads and runs hello_quantum.qasm
echo # Install : pip install qiskit qiskit-aer
echo # ============================================
echo.
echo # pip install qiskit qiskit-aer
echo.
echo from qiskit import QuantumCircuit
echo from qiskit_aer import AerSimulator
echo.
echo print^("Hello Quantum World from OpenQASM!"^)
echo.
echo # Load the QASM file
echo qc = QuantumCircuit.from_qasm_file^("hello_quantum.qasm"^)
echo.
echo print^("Circuit loaded from hello_quantum.qasm:"^)
echo print^(qc.draw^(^)^)
echo.
echo # Run on simulator
echo sim = AerSimulator^(^)
echo result = sim.run^(qc, shots=1024^).result^(^)
echo print^(f"Results: {result.get_counts^(^)}"^)
) > run_qasm.py

pip install qiskit qiskit-aer ipykernel jupyterlab --quiet
call deactivate
cd ..
echo [5/7] OpenQASM DONE.
echo.

REM ════════════════════════════════════════════
echo [6/7] Setting up QIR...
echo ════════════════════════════════════════════
mkdir qir
cd qir
python -m venv .venv
call .venv\Scripts\activate

REM Create sample Python file
(
echo # ============================================
echo # Hello Quantum World - QIR
echo # ^(Quantum Intermediate Representation^)
echo # Install : pip install pyqir
echo # ============================================
echo.
echo # pip install pyqir
echo.
echo from pyqir import BasicQisBuilder, SimpleModule
echo.
echo print^("Hello Quantum World from QIR!"^)
echo.
echo # Create a QIR module for a Bell State
echo module = SimpleModule^("hello_quantum_world", num_qubits=2, num_results=2^)
echo qis    = BasicQisBuilder^(module.builder^)
echo.
echo # Build Bell State using QIR instructions
echo qis.h^(module.qubits[0]^)                    # Hadamard on qubit 0
echo qis.cx^(module.qubits[0], module.qubits[1]^) # CNOT gate
echo qis.mz^(module.qubits[0], module.results[0]^)# Measure qubit 0
echo qis.mz^(module.qubits[1], module.results[1]^)# Measure qubit 1
echo.
echo # Print the generated LLVM IR ^(QIR output^)
echo print^("\nGenerated QIR ^(LLVM IR^):"^)
echo print^(module.ir^(^)^)
echo.
echo # Save QIR to a .ll file for hardware submission
echo with open^("hello_quantum.ll", "w"^) as f:
echo     f.write^(module.ir^(^)^)
echo print^("\nQIR saved to hello_quantum.ll"^)
) > hello_qir.py

pip install pyqir qsharp ipykernel jupyterlab --quiet
call deactivate
cd ..
echo [6/7] QIR DONE.
echo.

REM ════════════════════════════════════════════
echo [7/7] Setting up Python Classical...
echo ════════════════════════════════════════════
mkdir python-classical
cd python-classical
python -m venv .venv
call .venv\Scripts\activate

REM Create sample Python file
(
echo # ============================================
echo # Hello Classical World - Python
echo # No additional installs required!
echo # Built-in Python modules only.
echo # ============================================
echo.
echo # ── Imports ─────────────────────────────────
echo import math
echo import random
echo import datetime
echo.
echo # ── Hello Classical World ────────────────────
echo print^("=" * 45^)
echo print^("   Hello Classical World from Python!"^)
echo print^("=" * 45^)
echo print^(^)
echo.
echo # ── Basic Data Types ────────────────────────
echo print^("--- Basic Data Types ---"^)
echo name      = "Quantum Learner"
echo age       = 25
echo gpa       = 9.87
echo is_active = True
echo print^(f"Name     : {name}"^)
echo print^(f"Age      : {age}"^)
echo print^(f"GPA      : {gpa}"^)
echo print^(f"Active   : {is_active}"^)
echo print^(^)
echo.
echo # ── Data Structures ─────────────────────────
echo print^("--- Data Structures ---"^)
echo my_list   = [1, 2, 3, 4, 5]
echo my_tuple  = ^(10, 20, 30^)
echo my_dict   = {"language": "Python", "version": 3.11}
echo my_set    = {1, 2, 3, 2, 1}
echo print^(f"List     : {my_list}"^)
echo print^(f"Tuple    : {my_tuple}"^)
echo print^(f"Dict     : {my_dict}"^)
echo print^(f"Set      : {my_set}"^)
echo print^(^)
echo.
echo # ── Control Flow ────────────────────────────
echo print^("--- Control Flow ---"^)
echo for i in range^(1, 6^):
echo     if i %% 2 == 0:
echo         print^(f"  {i} is Even"^)
echo     else:
echo         print^(f"  {i} is Odd"^)
echo print^(^)
echo.
echo # ── Functions ───────────────────────────────
echo print^("--- Functions ---"^)
echo def greet^(person^):
echo     return f"Hello, {person}! Welcome to Classical Computing."
echo.
echo def factorial^(n^):
echo     return 1 if n == 0 else n * factorial^(n - 1^)
echo.
echo def is_prime^(n^):
echo     if n ^< 2: return False
echo     for i in range^(2, int^(math.sqrt^(n^)^) + 1^):
echo         if n %% i == 0: return False
echo     return True
echo.
echo print^(greet^("Student"^)^)
echo print^(f"Factorial of 6 : {factorial^(6^)}"^)
echo print^(f"Is 17 prime?   : {is_prime^(17^)}"^)
echo print^(^)
echo.
echo # ── List Comprehension ──────────────────────
echo print^("--- List Comprehension ---"^)
echo squares = [x**2 for x in range^(1, 6^)]
echo evens   = [x for x in range^(1, 21^) if x %% 2 == 0]
echo print^(f"Squares  : {squares}"^)
echo print^(f"Evens    : {evens}"^)
echo print^(^)
echo.
echo # ── Classes ─────────────────────────────────
echo print^("--- Classes ---"^)
echo class Computer:
echo     def __init__^(self, brand, ram_gb^):
echo         self.brand  = brand
echo         self.ram_gb = ram_gb
echo.
echo     def specs^(self^):
echo         return f"{self.brand} with {self.ram_gb}GB RAM"
echo.
echo     def __str__^(self^):
echo         return self.specs^(^)
echo.
echo pc = Computer^("Dell", 16^)
echo print^(f"Computer : {pc}"^)
echo print^(^)
echo.
echo # ── Math and Random ─────────────────────────
echo print^("--- Math and Random ---"^)
echo print^(f"Pi          : {math.pi:.6f}"^)
echo print^(f"Sqrt of 144 : {math.sqrt^(144^)}"^)
echo print^(f"Random int  : {random.randint^(1, 100^)}"^)
echo print^(^)
echo.
echo # ── Date and Time ───────────────────────────
echo print^("--- Date and Time ---"^)
echo now = datetime.datetime.now^(^)
echo print^(f"Current Time: {now.strftime^('%Y-%m-%d %H:%M:%S'^)}"^)
echo print^(^)
echo.
echo print^("=" * 45^)
echo print^(" Classical World run complete!"^)
echo print^("=" * 45^)
) > hello_classical.py

pip install ipykernel jupyterlab --quiet
call deactivate
cd ..
echo [7/7] Python Classical DONE.
echo.

REM ════════════════════════════════════════════
echo ============================================
echo  ALL 7 DIRECTORIES CREATED SUCCESSFULLY!
echo ============================================
echo.
tree /F quantum-workspace
echo.
echo ============================================