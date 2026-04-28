"""Qiskit File 1: Hello Classical World

Module: hello_classical_world
Description:
    This module demonstrates basic classical computing with Python.
    It serves as an introduction to Python functions before exploring quantum concepts.
    Equivalent to a Q# Hello World program but in the classical realm.

Concepts:
    - Python functions
    - Return statements
    - Module entry point (__main__)

Requirements:
    - None (pure Python)

Usage:
    python Qiskit1_Hello_Classical_World.py

Output:
    Prints: "Hello Classical World!"
"""

def hello_classical_world():
    """
    Returns a simple greeting string.
    Equivalent to classical function in Q#.
    """
    return "Hello Classical World!"

# Entry point guard: runs only when script is executed directly (not imported)
if __name__ == "__main__":
    # Call the function to get the greeting string
    greeting = hello_classical_world()
    # Print the greeting to standard output
    print(greeting)