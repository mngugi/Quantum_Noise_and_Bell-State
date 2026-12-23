# Loading the packages 
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import (
    NoiseModel,
    depolarizing_error,
)
from qiskit.quantum_info import (
    Statevector,
    DensityMatrix,
    state_fidelity,
)

# Ideal Bell state
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

ideal_state = Statevector.from_instruction(qc)

# Save the quantum state before measurement
qc.save_density_matrix()

noise_levels = [
    0.00,
    0.05,
    0.10,
    0.20,
    0.40,
    0.60,
    0.80,
    1.00,
]

print(
    f"{'Noise':<10}"
    f"{'Fidelity':<12}"
    f"{'Theory':<12}"
)

print("-" * 34)

for p in noise_levels:

    # Define a two-qubit depolarizing channel
    error = depolarizing_error(p, 2)

    noise_model = NoiseModel()

    # Apply noise after the CNOT gate
    noise_model.add_all_qubit_quantum_error(
        error,
        ["cx"],
    )

    simulator = AerSimulator(
        method="density_matrix",
        noise_model=noise_model,
    )

    compiled = transpile(
        qc,
        simulator,
        optimization_level=0,
        seed_transpiler=42,
    )

    result = simulator.run(
        compiled,
        seed_simulator=42,
    ).result()

    noisy_state = DensityMatrix(
        result.data(0)["density_matrix"]
    )

    fidelity = state_fidelity(
        ideal_state,
        noisy_state,
    )

    theoretical = 1 - 3 * p / 4

    print(
        f"{p:<10.2f}"
        f"{fidelity:<12.4f}"
        f"{theoretical:<12.4f}"
    )
