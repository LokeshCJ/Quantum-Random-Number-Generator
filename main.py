
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

simulator = AerSimulator()


# FEATURE 1: Quantum Random Bit Generator
def generate_random_bits():

    print("\n1. QUANTUM RANDOM BIT GENERATOR")

    circuit = QuantumCircuit(1, 1)
    circuit.h(0)
    circuit.measure(0, 0)

    compiled = transpile(circuit, simulator)
    result = simulator.run(compiled, shots=1000).result()
    counts = result.get_counts()

    print("Random bit counts:", counts)

    plt.figure(figsize=(6, 4))
    plt.bar(counts.keys(), counts.values(), edgecolor="black")
    plt.title("Quantum Random Bit Distribution")
    plt.xlabel("Random Bit")
    plt.ylabel("Frequency")
    plt.show()


# FEATURE 2: 8-bit Random Number Generator
def generate_random_numbers():

    print("\n2. 8-BIT QUANTUM RANDOM NUMBER GENERATOR")

    circuit = QuantumCircuit(8, 8)
    circuit.h(range(8))
    circuit.measure(range(8), range(8))

    compiled = transpile(circuit, simulator)
    result = simulator.run(
        compiled, shots=20, memory=True
    ).result()

    random_bits = result.get_memory()
    decimal_numbers = []

    for i, bits in enumerate(random_bits, start=1):
        binary = bits.replace(" ", "")
        decimal = int(binary, 2)
        decimal_numbers.append(decimal)

        print(f"{i}. Binary: {binary} | Decimal: {decimal}")

    return decimal_numbers


# FEATURE 3: Statistical Analysis
def analyze_numbers(numbers):

    print("\n3. RANDOM NUMBER STATISTICS")
    print("--------------------------------")
    print("Total numbers:", len(numbers))
    print("Minimum:", min(numbers))
    print("Maximum:", max(numbers))
    print("Average:", round(sum(numbers) / len(numbers), 2))
    print("Unique numbers:", len(set(numbers)))

    plt.figure(figsize=(9, 5))
    plt.hist(numbers, bins=10, edgecolor="black")
    plt.title("Distribution of Quantum Random Numbers")
    plt.xlabel("Generated Number")
    plt.ylabel("Frequency")
    plt.show()


# FEATURE 4: Quantum Dice Simulator
def quantum_dice():

    print("\n4. QUANTUM DICE SIMULATOR")

    circuit = QuantumCircuit(3, 3)
    circuit.h(range(3))
    circuit.measure(range(3), range(3))

    compiled = transpile(circuit, simulator)
    result = simulator.run(compiled, shots=100).result()
    counts = result.get_counts()

    frequencies = {value: 0 for value in range(8)}

    for binary, frequency in counts.items():
        value = int(binary.replace(" ", ""), 2)
        frequencies[value] = frequency

    for value, frequency in frequencies.items():
        print(f"Dice value: {value} | Frequency: {frequency}")

    plt.figure(figsize=(8, 5))
    plt.bar(
        frequencies.keys(),
        frequencies.values(),
        edgecolor="black"
    )
    plt.title("Quantum Dice Roll Distribution")
    plt.xlabel("Dice Value")
    plt.ylabel("Frequency")
    plt.xticks(range(8))
    plt.show()


# MAIN PROGRAM
if __name__ == "__main__":

    print("======================================")
    print(" QUANTUM RANDOM NUMBER GENERATOR")
    print("======================================")

    generate_random_bits()

    numbers = generate_random_numbers()

    analyze_numbers(numbers)

    quantum_dice()

    print("\nPROJECT EXECUTION COMPLETED!")
