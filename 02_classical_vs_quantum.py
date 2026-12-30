import numpy as np

# ==================================
# PART 1: CLASSICAL BIT
# ==================================

classical_bit = 0

print("CLASSICAL BIT")
print("Value:", classical_bit)


# ==================================
# PART 2: QUANTUM BIT
# ==================================

# Define computational basis states

zero = np.array([[1], [0]], dtype=complex)
one = np.array([[0], [1]], dtype=complex)

# Define amplitudes

alpha = 1 / np.sqrt(2)
beta = 1 / np.sqrt(2)

# Construct quantum state

qubit = alpha * zero + beta * one

print("\nQUANTUM BIT")
print("Quantum State:")
print(qubit)


# ==================================
# PART 3: MEASUREMENT PROBABILITIES
# ==================================

prob_zero = abs(alpha) ** 2
prob_one = abs(beta) ** 2

print("\nMeasurement Probabilities")

print("P(0):", prob_zero)
print("P(1):", prob_one)


# ==================================
# PART 4: NORMALIZATION CHECK
# ==================================

total_probability = prob_zero + prob_one

print("\nNormalization Check:")
print("Total Probability:", total_probability)

if np.isclose(total_probability, 1):
    print("Valid quantum state")

else:
    print("Invalid quantum state")