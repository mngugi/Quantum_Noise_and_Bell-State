from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.quantum_info import (
    Statevector,
    DensityMatrix,
    state_fidelity,
)

# Step 1: Prepare the Bell state
qc = QuantumCircuit(2)

qc.h(0)
qc.cx(0, 1)

# Step 2: Obtain the ideal quantum state
ideal_state = Statevector.from_instruction(qc)

print("IDEAL BELL STATE")
print(ideal_state)

# Step 3: Measure both qubits
measured = qc.copy()
measured.measure_all()

# Step 4: Run the simulation
simulator = AerSimulator()

compiled = transpile(
    measured,
    simulator,
    seed_transpiler=42,
)

result = simulator.run(
    compiled,
    shots=10000,
    seed_simulator=42,
).result()

counts = result.get_counts()

print("\nMEASUREMENT RESULTS")
print(counts)

# Step 5: Calculate correlation
total = sum(counts.values())

correct = (
    counts.get("00", 0)
    + counts.get("11", 0)
)

correlation = correct / total

print(f"\nCorrelation: {correlation:.2%}")

print("\nQUANTUM CIRCUIT")
print(qc.draw())
