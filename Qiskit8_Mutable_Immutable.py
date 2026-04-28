"""Qiskit File 8: Mutable vs Immutable Data

Module: mutable_immutable
Description:
    This module explains the difference between mutable and immutable objects in Python.
    Understanding this distinction is crucial for avoiding bugs in programming.

Key Concepts:
    
    IMMUTABLE objects: Cannot change after creation
        - Examples: int, float, str, tuple, bool
        - Behavior: x = x + 5 creates a NEW object, x is just reassigned
        - Advantages: safe to use as dictionary keys, thread-safe
        - Operations: create modified copy, original unchanged
    
    MUTABLE objects: Can change after creation
        - Examples: list, dict, set
        - Behavior: arr[0] = 99 modifies the SAME object in memory
        - Advantages: efficient for large collections
        - Disadvantages: must be careful with references

Memory Model:
    
    Immutable (int = 10, then x = x + 5):
        - Memory: 10 stored at address A
        - Reassignment: 15 stored at address B, x points to B
        - Original 10 garbage collected if unused
    
    Mutable (arr = [1,2,3], then arr[0] = 99):
        - Memory: [1,2,3] stored at address A
        - Modification: [99,2,3] at SAME address A
        - arr still points to same address

Practical Examples:
    
    Immutable:
        int: x = 10; x = x + 5  # Creates new int
        str: s = "Qiskit"; s = s.upper()  # str.upper() returns new string
        float: angle = 3.14; angle = angle * 2  # New float
    
    Mutable:
        list: arr = [1,2]; arr.append(3)  # Same list object modified
        dict: d = {}; d['key'] = 'value'  # Same dict modified

Impact on Quantum Programming:
    - Parameters (float angles): immutable, safe to pass to functions
    - QuantumCircuit: mutable, modifications affect the object
    - Results lists: mutable, modifications tracked
    - Parameter names (str): immutable, safe as identifiers

Requirements:
    - None (pure Python)

Usage:
    python Qiskit8_Mutable_Immutable.py
    
Best Practices:
    - Be aware when copying mutable objects (use .copy() or copy module)
    - Immutable defaults to copying behavior (safe)
    - Understand object identity vs equality (is vs ==)
"""

# Example 1: Immutable object (int)
# Integers are immutable - cannot be changed after creation
x = 10  # Create integer with value 10
# Operation: x = x + 5
# This doesn't modify the original 10
# Instead, it creates a NEW integer 15 and assigns to variable x
x = x + 5  # Creating new object, not modifying old one

# Example 2: Mutable object (list)
# Lists are mutable - can be changed after creation
arr = [1, 2, 3]  # Create list with three elements
# Operation: arr[0] = 99
# This MODIFIES the existing list in memory
# The list object is changed, same object at same memory location
arr[0] = 99  # Modifying same list object, not creating new one

# Print both variables to show results
# x will be 15 (immutable: 10 was replaced)
# arr will be [99, 2, 3] (mutable: list was modified)
print("Immutable:", x)
print("Mutable:", arr)