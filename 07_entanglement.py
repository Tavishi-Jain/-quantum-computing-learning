import numpy as np


# Define basis states

zero = np.array([1, 0], dtype=complex)

one = np.array([0, 1], dtype=complex)


# Construct |00>

state_00 = np.kron(zero, zero)


# Construct |11>

state_11 = np.kron(one, one)


# Construct Bell State

bell_state = (state_00 + state_11) / np.sqrt(2)

print("Bell State:")
print(bell_state)


# Calculate measurement probabilities

probabilities = np.abs(bell_state) ** 2

print("\nMeasurement Probabilities:")

print("P(00):", probabilities[0])
print("P(01):", probabilities[1])
print("P(10):", probabilities[2])
print("P(11):", probabilities[3])


# Check normalization

normalization = np.vdot(
    bell_state,
    bell_state
).real

print("\nNormalization:", normalization)


# Check whether the state is entangled

# Arrange amplitudes into a 2x2 matrix

coefficient_matrix = bell_state.reshape(2, 2)

determinant = np.linalg.det(coefficient_matrix)

print("\nDeterminant:", determinant)

if not np.isclose(determinant, 0):
    print("The state is entangled.")

else:
    print("The state is separable.")