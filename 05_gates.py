import numpy as np

from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector


# =================================
# CIRCUIT 1: PAULI-X GATE
# =================================

qc1 = QuantumCircuit(1)

qc1.x(0)

state1 = Statevector.from_instruction(qc1)

print("PAULI-X GATE")
print(state1)

print(qc1.draw())


# =================================
# CIRCUIT 2: HADAMARD GATE
# =================================

qc2 = QuantumCircuit(1)

qc2.h(0)

state2 = Statevector.from_instruction(qc2)

print("\nHADAMARD GATE")
print(state2)

print(qc2.draw())


# =================================
# CIRCUIT 3: PAULI-Z GATE
# =================================

qc3 = QuantumCircuit(1)

qc3.h(0)
qc3.z(0)

state3 = Statevector.from_instruction(qc3)

print("\nPAULI-Z GATE")
print(state3)


# =================================
# CIRCUIT 4: CNOT GATE
# =================================

qc4 = QuantumCircuit(2)

qc4.x(0)

qc4.cx(0, 1)

state4 = Statevector.from_instruction(qc4)

print("\nCNOT GATE")
print(state4)

print(qc4.draw())