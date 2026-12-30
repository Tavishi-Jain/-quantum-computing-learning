import numpy as np

# Define quantum state

alpha = 1 / np.sqrt(2)
beta = 1 / np.sqrt(2)

psi = np.array([alpha, beta], dtype=complex)

# Calculate probabilities

probabilities = np.abs(psi) ** 2

print("Quantum State:", psi)

print("\nMeasurement Probabilities:")
print("P(0):", probabilities[0])
print("P(1):", probabilities[1])


# Perform one measurement

rng = np.random.default_rng()

outcome = rng.choice(
    [0, 1],
    p=probabilities
)

print("\nMeasurement Outcome:", outcome)


# State collapse

if outcome == 0:
    collapsed_state = np.array([1, 0])

else:
    collapsed_state = np.array([0, 1])

print("Collapsed State:", collapsed_state)


# Perform 1000 independent measurements

shots = 1000

results = rng.choice(
    [0, 1],
    size=shots,
    p=probabilities
)

counts = {
    0: np.count_nonzero(results == 0),
    1: np.count_nonzero(results == 1)
}

print("\nMeasurement Results:")
print(counts)