import numpy as np


# Define single-qubit states

zero = np.array([1, 0], dtype=complex)

one = np.array([0, 1], dtype=complex)


# =================================
# TENSOR PRODUCT 1
# =================================

state_00 = np.kron(zero, zero)

print("|00>:")
print(state_00)


# =================================
# TENSOR PRODUCT 2
# =================================

state_01 = np.kron(zero, one)

print("\n|01>:")
print(state_01)


# =================================
# TENSOR PRODUCT 3
# =================================

state_10 = np.kron(one, zero)

print("\n|10>:")
print(state_10)


# =================================
# TENSOR PRODUCT 4
# =================================

state_11 = np.kron(one, one)

print("\n|11>:")
print(state_11)


# =================================
# SUPERPOSITION + TENSOR PRODUCT
# =================================

plus = (zero + one) / np.sqrt(2)

combined_state = np.kron(plus, zero)

print("\nSuperposition Composite State:")
print(combined_state)