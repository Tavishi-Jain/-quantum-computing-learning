
import numpy as np

# Step 1: Define the two basis states

zero = np.array([[1], [0]])
one = np.array([[0], [1]])

print("State |0> :")
print(zero)

print("\nState |1> :")
print(one)

# Step 2: Define a qubit in superposition

alpha = 1 / np.sqrt(2)
beta = 1 / np.sqrt(2)

qubit = alpha * zero + beta * one

print("\nQubit State:")
print(qubit)

# Step 3: Calculate measurement probabilities

prob_zero = abs(alpha) ** 2
prob_one = abs(beta) ** 2

print("\nMeasurement Probabilities:")

print("Probability of 0:", prob_zero)
print("Probability of 1:", prob_one)

# Step 4: Verify normalization

total_probability = prob_zero + prob_one

print("\nTotal Probability:", total_probability)