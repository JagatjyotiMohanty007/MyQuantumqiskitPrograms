"""Qiskit File 6: Classical Data Types

Module: classical_data_types
Description:
    This module demonstrates Python's fundamental classical data types.
    Essential background for understanding data manipulation in quantum programs.

Python Data Types Covered:
    1. int: Integer numbers (e.g., 42)
       - Unlimited precision
       - Operations: +, -, *, //, %, **
    
    2. float: Floating-point numbers (e.g., 3.14)
       - IEEE 754 standard
       - Used for angles in quantum gates (radians)
    
    3. bool: Boolean values (True, False)
       - Basis for control flow (if statements)
    
    4. str: Strings (text, e.g., "Qiskit")
       - Used for labels and output
    
    5. list: Mutable sequences [1, 2, 3]
       - Can be modified after creation
       - Indexed from 0
    
    6. tuple: Immutable sequences (1, 2)
       - Fixed size, cannot be modified
       - Useful as dictionary keys

Usage in Quantum Programming:
    - ints: qubit indices, shot counts, gate parameters
    - floats: rotation angles (theta, phi)
    - bools: conditional gates, measure_all flags
    - strs: register names, result analysis
    - lists: multiple qubit operations, parameter sweeps
    - tuples: circuit specifications

Requirements:
    - None (pure Python)

Usage:
    python Qiskit6_Classical_Data_Types.py
"""

# Function to demonstrate Python's basic data types
def show_classical_types():
    # int: Integer type for whole numbers
    # Used in quantum: qubit indices, shot counts, gate repeat counts
    i = 42
    
    # float: Floating-point type for decimal numbers
    # Used in quantum: rotation angles (in radians) for quantum gates
    d = 3.14
    
    # bool: Boolean type with values True or False
    # Used in quantum: conditional gate application, measure_all flags
    b = True
    
    # str: String type for text/characters
    # Used in quantum: register names, circuit labels, output messages
    s = "Qiskit"
    
    # list: Mutable sequence (can be modified after creation)
    # Used in quantum: multiple qubit indices, parameter sweeps
    arr = [1, 2, 3]
    
    # tuple: Immutable sequence (cannot be modified after creation)
    # Used in quantum: circuit specifications, register tuples
    t = (1, 2)

    # Print all variables separated by spaces
    print(i, d, b, s, arr, t)

# Entry point guard: run only when script executed directly
if __name__ == "__main__":
    # Call function to display classical data types
    show_classical_types()