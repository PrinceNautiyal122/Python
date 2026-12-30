from qiskit import QuantumCircuit, Aer, execute
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt
import math

# -----------------------------
# Secret password (1011)
# -----------------------------
password = "1011"
n = len(password)

# -----------------------------
# Oracle definition
# -----------------------------
def oracle(qc):
    # Flip qubits where password bit is 0
    for i, bit in enumerate(password):
        if bit == '0':
            qc.x(i)

    # Multi-controlled Z gate
    qc.h(n-1)
    qc.mcx(list(range(n-1)), n-1)
    qc.h(n-1)

    # Undo X gates
    for i, bit in enumerate(password):
        if bit == '0':
            qc.x(i)

# -----------------------------
# Diffusion operator
# -----------------------------
def diffuser(qc):
    qc.h(range(n))
    qc.x(range(n))

    qc.h(n-1)
    qc.mcx(list(range(n-1)), n-1)
    qc.h(n-1)

    qc.x(range(n))
    qc.h(range(n))

# -----------------------------
# Quantum circuit
# -----------------------------
qc = QuantumCircuit(n, n)

# Step 1: Superposition
qc.h(range(n))

# Step 2: Grover iterations
iterations = int(math.pi/4 * math.sqrt(2**n))
for _ in range(iterations):
    oracle(qc)
    diffuser(qc)

# Step 3: Measurement
qc.measure(range(n), range(n))

# -----------------------------
# Simulation
# -----------------------------
backend = Aer.get_backend('qasm_simulator')
result = execute(qc, backend, shots=1024).result()
counts = result.get_counts()

print("Measurement Results:", counts)
plot_histogram(counts)
plt.show()
