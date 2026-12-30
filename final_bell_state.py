from qiskit import QuantumCircuit, transpile

from qiskit_aer import AerSimulator

from qiskit.quantum_info import Statevector


# ======================================
# STEP 1: CREATE QUANTUM CIRCUIT
# ======================================

qc = QuantumCircuit(2, 2)


# ======================================
# STEP 2: APPLY HADAMARD GATE
# ======================================

qc.h(0)


# ======================================
# STEP 3: APPLY CNOT GATE
# ======================================

qc.cx(0, 1)


# ======================================
# STEP 4: VERIFY BELL STATE
# ======================================

state = Statevector.from_instruction(qc)

print("Generated Bell State:")
print(state)

print("\nState Probabilities:")
print(state.probabilities())


# ======================================
# STEP 5: ADD MEASUREMENTS
# ======================================

qc.measure([0, 1], [0, 1])

print("\nQuantum Circuit:")
print(qc.draw())


# ======================================
# STEP 6: SIMULATE CIRCUIT
# ======================================

simulator = AerSimulator()

compiled_circuit = transpile(
    qc,
    simulator
)

result = simulator.run(
    compiled_circuit,
    shots=1000
).result()


# ======================================
# STEP 7: DISPLAY RESULTS
# ======================================

counts = result.get_counts()

print("\nMeasurement Results:")
print(counts)