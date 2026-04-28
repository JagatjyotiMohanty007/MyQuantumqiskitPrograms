"""Qiskit File 16: Visualizing Circuits and Results

Module: circuit_visualization
Description:
    This module demonstrates various visualization techniques for quantum circuits
    and measurement results. Visualization is essential for understanding and
    communicating quantum algorithms.

Why Visualization Matters:
    
    1. Understanding: See circuit structure and gates at a glance
    2. Debugging: Spot errors in circuit construction
    3. Communication: Convey algorithm ideas to others
    4. Analysis: Interpret measurement results visually
    5. Publication: Professional figures for papers

Visualization Types:

1. Text Diagram (ASCII) - (6A)
    
    Syntax:
        print(qc.draw(output='text'))
    
    Output:
        ┌───────┐
        q: │ H └M└
        └───────┛
    
    Advantages:
        - No dependencies (works everywhere)
        - Quick and simple
        - Good for terminal/console output
        - Works in notebooks
    
    Disadvantages:
        - Basic appearance
        - Limited customization
        - May be cluttered for large circuits
    
    Use Cases:
        - Quick debugging
        - Terminal environments
        - Documentation examples
        - Educational materials

2. Matplotlib Diagram - Black & White (6B)
    
    Syntax:
        fig = qc.draw(output='mpl', style={'name': 'bw'})
        fig.savefig('circuit_bw.png', dpi=150, bbox_inches='tight')
        plt.show()  # Display in notebook (requires plt import)
    
    Advantages:
        - Professional appearance
        - High quality (scalable)
        - Can save as PNG, PDF, SVG
        - DPI control for resolution
    
    Disadvantages:
        - Requires matplotlib
        - Slower for large circuits
        - Still somewhat generic
    
    Style Options:
        - 'bw': Black and white (publication ready)
        - 'default': Standard colors
        - 'clifford': Colorful Clifford gates style
        - 'iqx': IBM Quantum xperience style
    
    Save Options:
        fig.savefig('circuit.png', dpi=150, bbox_inches='tight')
        fig.savefig('circuit.pdf', dpi=150, bbox_inches='tight')
    
    DPI Considerations:
        - dpi=72: Screen quality (web)
        - dpi=150: Good quality (presentations)
        - dpi=300: Publication quality (print)
    
    Use Cases:
        - Research papers
        - Presentations
        - Blog posts
        - Educational materials

3. Matplotlib Diagram - Color (6C)
    
    Syntax:
        fig = qc.draw(output='mpl', style={'name': 'clifford'})
    
    Advantages:
        - Visually appealing
        - Different gate types colored
        - Easier to distinguish gates
        - Better for presentations
    
    Style Choices:
        - 'default': Standard Qiskit colors
        - 'clifford': Colorful (good contrast)
        - 'iqx': IBM Quantum style
    
    Use Cases:
        - Presentations
        - Video tutorials
        - Websites
        - Educational materials

4. Histogram of Measurement Results (6D)
    
    Syntax:
        from qiskit.visualization import plot_histogram
        counts = sim.run(qc, shots=2048).result().get_counts()
        fig = plot_histogram(counts, title="My Circuit Results")
        fig.savefig('histogram.png')
    
    What It Shows:
        - Bar chart of measurement outcomes
        - Height = count for each outcome
        - X-axis = measured states (e.g., '00', '01', '10', '11')
        - Y-axis = number of counts
    
    Output:
        Visual representation of probability distribution
    
    Customization:
        plot_histogram(counts,
                      title='My Results',
                      color=['#1f77b4'],
                      legend=['Run 1'])
    
    Advantages:
        - Clear visualization of probabilities
        - Easy to compare outcomes
        - Shows statistical distribution
    
    Use Cases:
        - Presenting results
        - Algorithm validation
        - Performance comparison
        - Statistical analysis

5. Bloch Sphere Visualization (6E)
    
    Syntax:
        from qiskit.visualization import plot_bloch_multivector
        qc_sv = QuantumCircuit(1)
        qc_sv.h(0)
        qc_sv.save_statevector()
        sim_sv = AerSimulator(method='statevector')
        sv = sim_sv.run(qc_sv).result().get_statevector()
        fig = plot_bloch_multivector(sv)
        fig.savefig('bloch.png')
    
    What Is Bloch Sphere?
        - 3D representation of single-qubit state
        - North pole: |0⟩ state
        - South pole: |1⟩ state
        - Equator: superpositions
        - Vector from center to surface = state
    
    Important Points:
        - Only for single qubits (or individual qubits)
        - State vector required (needs statevector simulation)
        - Arrow shows current state as 3D vector
        - Magnitude always 1 (unit sphere)
    
    Special States on Bloch Sphere:
        |0⟩: North pole (0, 0, 1)
        |1⟩: South pole (0, 0, -1)
        |+⟩: East pole (1, 0, 0) = (|0⟩+|1⟩)/√2
        |-⟩: West pole (-1, 0, 0) = (|0⟩-|1⟩)/√2
        |+i⟩: North (0, 1, 0) = (|0⟩+i|1⟩)/√2
        |-i⟩: South (0, -1, 0) = (|0⟩-i|1⟩)/√2
    
    Gate Effects on Bloch:
        - H gate: 180° rotation around [1, 1, 0] axis
        - X gate: 180° rotation around X-axis
        - Y gate: 180° rotation around Y-axis
        - Z gate: 180° rotation around Z-axis
        - Rx(θ): θ rotation around X-axis
        - Ry(θ): θ rotation around Y-axis
        - Rz(θ): θ rotation around Z-axis
    
    Multi-Qubit Limitation:
        - Bloch sphere only for qubits individually
        - Entangled states: no classical visualization
        - plot_bloch_multivector() shows all qubits separately
        - Doesn't show entanglement relationships
    
    Advantages:
        - Intuitive geometric understanding
        - Gate rotations visualized clearly
        - Useful for education
        - Helps understand Rabi oscillations
    
    Disadvantages:
        - Only single-qubit states
        - Doesn't show multi-qubit information
        - Requires statevector simulation
        - Limited to 2-level systems
    
    Use Cases:
        - Educational materials
        - Bloch sphere animations
        - Understanding rotations
        - Visualizing state evolution

Advanced Visualization Techniques:
    
    Circuit Composition:
        Can compose multiple circuits visually
        Shows modular circuit structure
    
    Gate Count Analysis:
        Count gates by type
        Estimate circuit depth
        Analyze resource usage
    
    Timing Diagram:
        Shows gate execution in time
        Identifies critical paths
        Visualizes parallelization

Visualization Best Practices:
    
    1. Choose right visualization for purpose:
       - Text: Quick tests
       - Matplotlib: Communications
       - Histogram: Results analysis
       - Bloch: Educational
    
    2. Label everything:
       - Title: What is this circuit?
       - Axis labels: What does each show?
       - Legend: If comparing multiple runs
    
    3. Quality considerations:
       - Publication: DPI 300+
       - Web: DPI 72-150
       - Presentation: Color, large fonts
    
    4. File formats:
       - PNG: Web, presentations
       - PDF: Papers, scalable
       - SVG: Web, editing

Performance Considerations:
    
    Text output: Instant
    Matplotlib single circuit: ~1 second
    Matplotlib large circuit: ~5 seconds
    Histogram: ~1 second
    Bloch sphere: ~1 second

Requirements:
    - pip install qiskit qiskit-aer matplotlib pylatexenc

Usage:
    python Qiskit16_Circuit_Visualization.py

Output:
    - Prints ASCII circuit diagram
    - Generates PNG files (circuit_diagram.png, histogram.png, etc.)
    - Can open PNG files in VS Code to view

Key Takeaways:
    - Multiple visualization methods serve different purposes
    - Choose visualization based on audience and goal
    - Professional circuits need matplotlib
    - Bloch sphere great for education
    - Histograms essential for result analysis
"""

from qiskit import QuantumCircuit  # Circuit class
from qiskit_aer import AerSimulator  # Simulator
from qiskit.visualization import plot_histogram, plot_bloch_multivector  # Visualization tools
import matplotlib.pyplot as plt  # Plotting library
 
# Create a sample Bell State circuit (will visualize this)
qc = QuantumCircuit(2, 2)
# Hadamard on qubit 0 (superposition)
qc.h(0)
# CNOT for entanglement
qc.cx(0, 1)
# Measure both qubits
qc.measure([0, 1], [0, 1])
 
# ══ 6A: Text diagram ════════════════════════════════════════════════════
# Text output requires no dependencies, works everywhere
print("=== 6A: Text Diagram ===")
# draw(output='text') returns ASCII circuit diagram
print(qc.draw(output='text'))
 
# ══ 6B: Matplotlib B&W diagram – save to file ═══════════════════════════
# output='mpl' creates matplotlib figure
# style parameters control appearance
fig = qc.draw(output='mpl', style={'name': 'bw'})  # bw = black & white
# Save figure as PNG with 150 DPI resolution
fig.savefig('circuit_diagram.png', dpi=150, bbox_inches='tight')
print("\n=== 6B: Circuit saved to 'circuit_diagram.png' ===")
 
# ══ 6C: Matplotlib with color style ════════════════════════════════════
# clifford style adds colors for different gate types
fig2 = qc.draw(output='mpl', style={'name': 'clifford'})  # colorful
fig2.savefig('circuit_color.png', dpi=150, bbox_inches='tight')
print("=== 6C: Color circuit saved to 'circuit_color.png' ===")
 
# ══ 6D: Histogram of measurement counts ════════════════════════════════
# Create simulator and run circuit
sim = AerSimulator()
# Execute circuit 2048 times
counts = sim.run(qc, shots=2048).result().get_counts()
# plot_histogram creates bar chart of measurement outcomes
fig3 = plot_histogram(counts, title="Bell State Measurement Distribution")
# Save histogram image
fig3.savefig('histogram.png', dpi=150, bbox_inches='tight')
print("=== 6D: Histogram saved to 'histogram.png' ===")
# Print actual counts for reference
print("Counts:", counts)
 
# ══ 6E: Bloch sphere visualization ═════════════════════════════════════
# Create single-qubit circuit for Bloch sphere visualization
qc_sv = QuantumCircuit(1)
# Apply Hadamard: |0⟩ → |+⟩ (east pole of Bloch sphere)
qc_sv.h(0)
# Must save statevector to visualize (need exact state)
qc_sv.save_statevector()
 
# Create statevector simulator (exact state computation)
sim_sv = AerSimulator(method='statevector')
# Run and extract statevector
sv = sim_sv.run(qc_sv).result().get_statevector()
 
# plot_bloch_multivector shows state on Bloch sphere
fig4 = plot_bloch_multivector(sv)
fig4.savefig('bloch_sphere.png', dpi=150, bbox_inches='tight')
print("=== 6E: Bloch sphere saved to 'bloch_sphere.png' ===")
 
print("\nAll visualizations complete. Open .png files in VS Code to view.")