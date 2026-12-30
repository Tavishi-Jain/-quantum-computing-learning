# Quantum Computing Learning Journey

A beginner-friendly, hands-on journey into Quantum Computing using Python, NumPy and Qiskit.

This repository documents my learning and implementation of fundamental quantum computing concepts, starting from qubits and superposition and progressing towards quantum entanglement and Bell State generation.

The objective is not just to understand theoretical concepts but also to explore their mathematical foundations and implement them through Python.

## Learning Objectives

- Understand the fundamentals of Quantum Computing.
- Learn how quantum states are represented mathematically.
- Understand superposition and quantum measurement.
- Explore quantum gates and circuit operations.
- Understand tensor products and composite quantum systems.
- Learn the mathematical foundations of quantum entanglement.
- Implement and simulate a Bell State using Qiskit.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| NumPy | Mathematical operations, vectors and matrices |
| Qiskit | Quantum circuit construction |
| Qiskit Aer | Quantum circuit simulation |
| VS Code | Development environment |

## Project Structure

```text
quantum-computing-learning/
│
├── 01_qubits.py
├── 02_classical_vs_quantum.py
├── 03_postulates.py
├── 04_measurement.py
├── 05_gates.py
├── 06_tensor_product.py
├── 07_entanglement.py
│
├── final_bell_state.py
│
├── README.md
└── requirements.txt
```

## Learning Modules

### 01. Qubits and Superposition

File: `01_qubits.py`

- Introduction to quantum bits.
- Computational basis states.
- Quantum state representation.
- Probability amplitudes.
- Superposition.
- State normalization.

### 02. Classical Bit vs Quantum Bit

File: `02_classical_vs_quantum.py`

- Classical and quantum information representation.
- Differences between bits and qubits.
- Quantum superposition versus classical randomness.
- Understanding probability amplitudes and phase.

### 03. Postulates of Quantum Mechanics

File: `03_postulates.py`

Exploration of four foundational postulates:

1. Quantum state representation.
2. Unitary evolution of quantum states.
3. Quantum measurement.
4. Composite quantum systems.

Includes mathematical implementations of state normalization, unitary transformations and tensor products.

### 04. Quantum Measurement

File: `04_measurement.py`

- Born Rule.
- Measurement probabilities.
- Quantum state collapse.
- Measurement operators.
- Repeated measurements and simulation shots.

### 05. Quantum Circuits and Gates

File: `05_gates.py`

Implementation and exploration of fundamental quantum gates:

- Pauli-X Gate.
- Pauli-Y Gate.
- Pauli-Z Gate.
- Hadamard Gate.
- Controlled-NOT (CNOT) Gate.

Introduction to quantum circuit construction using Qiskit.

### 06. Tensor Product and Composite Quantum Systems

File: `06_tensor_product.py`

- Understanding multi-qubit systems.
- Tensor product operations.
- Kronecker product implementation using NumPy.
- Two-qubit and three-qubit state representations.
- Computational basis states.

### 07. Quantum Entanglement

File: `07_entanglement.py`

- Understanding quantum entanglement.
- Separable and entangled states.
- Mathematical representation of Bell States.
- State normalization.
- Mathematical verification of entanglement using the coefficient matrix.

## Final Project: Bell State Generation

File: `final_bell_state.py`

The final objective is to construct and simulate a Bell State using Qiskit.

Target quantum state:

**Bell State (Phi Plus):**

|Φ⁺⟩ = (|00⟩ + |11⟩) / √2

### Quantum Circuit

The circuit uses two qubits and two quantum gates:

1. Hadamard Gate applied to the first qubit.
2. CNOT Gate applied using the first qubit as control and the second as target.

### Mathematical Transformation

Initial state:

|ψ₀⟩ = |00⟩

After applying the Hadamard gate:

|ψ₁⟩ = (|00⟩ + |10⟩) / √2

After applying the CNOT gate:

|ψ₂⟩ = (|00⟩ + |11⟩) / √2

The resulting state is an entangled Bell State.

### Expected Measurement Distribution

For 1000 simulation shots, the expected distribution is approximately:

| Measurement | Probability |
|---|---:|
| 00 | 50% |
| 01 | 0% |
| 10 | 0% |
| 11 | 50% |

The actual counts may vary slightly due to probabilistic measurement.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/quantum-computing-learning.git
```

### 2. Navigate to the Project

```bash
cd quantum-computing-learning
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run Individual Modules

For example:

```bash
python 01_qubits.py
```

Or run the final Bell State implementation:

```bash
python final_bell_state.py
```

## Learning Approach

Each module follows a structured learning process:

1. Theoretical understanding.
2. Mathematical foundation.
3. Python implementation.
4. Practical experimentation.
5. Knowledge assessment.

Each topic has an independent Python implementation to maintain modularity and make individual concepts easier to understand and experiment with.

## Current Status

The repository is being developed as a progressive learning project.

| Module | Status |
|---|---|
| Qubits and Superposition | Learning implementation |
| Classical vs Quantum Bits | Learning implementation |
| Quantum Mechanics Postulates | Learning implementation |
| Quantum Measurement | Learning implementation |
| Quantum Gates | Learning implementation |
| Tensor Products | Learning implementation |
| Quantum Entanglement | Learning implementation |
| Bell State Generation | Final implementation |

## Future Scope

Potential areas for further exploration:

- Quantum teleportation.
- Quantum interference.
- Bloch sphere representation.
- Quantum algorithms.
- Quantum error correction.
- More advanced multi-qubit circuits.

## Author

**Tavishi Jain**

GitHub: [@Tavishi-Jain](https://github.com/Tavishi-Jain)

LinkedIn: [Tavishi Jain](https://www.linkedin.com/in/tavishi-jain-11895538a/)

---

*Learning Quantum Computing through mathematics, experimentation and implementation.*
