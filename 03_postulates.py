import numpy as np

# =====================================
# POSTULATE 1: STATE REPRESENTATION
# =====================================

zero = np.array([[1], [0]], dtype=complex)

one = np.array([[0], [1]], dtype=complex)

alpha = np.sqrt(3) / 2
beta = 1 / 2

psi = alpha * zero + beta * one

print("POSTULATE 1: QUANTUM STATE")
print(psi)


# =====================================
# NORMALIZATION CHECK
# =====================================

normalization = np.vdot(psi, psi).real

print("\nNormalization:", normalization)


# =====================================
# POSTULATE 2: STATE EVOLUTION
# =====================================

H = (1 / np.sqrt(2)) * np.array([
    [1, 1],
    [1, -1]
])

initial_state = zero

final_state = H @ initial_state

print("\nPOSTULATE 2: STATE EVOLUTION")
print("Initial State:")
print(initial_state)

print("Final State:")
print(final_state)


# =====================================
# POSTULATE 3: MEASUREMENT
# =====================================

prob_zero = abs(final_state[0, 0]) ** 2

prob_one = abs(final_state[1, 0]) ** 2

print("\nPOSTULATE 3: MEASUREMENT")

print("Probability of 0:", prob_zero)
print("Probability of 1:", prob_one)


# =====================================
# POSTULATE 4: COMPOSITE SYSTEMS
# =====================================

two_qubit_state = np.kron(zero, one)

print("\nPOSTULATE 4: COMPOSITE SYSTEM")

print("Tensor Product of |0> and |1>:")
print(two_qubit_state)