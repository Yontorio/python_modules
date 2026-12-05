#!/usr/bin/env python3

import importlib
import sys


DEPENDENCIES: dict[str, str] = {
    "numpy": "Numerical computation",
    "pandas": "Data manipulation",
    "matplotlib": "Visualization",
}


def load_dependencies() -> dict[str, object]:
    loaded: dict[str, object] = {}

    print("LOADING STATUS: Loading programs...")
    print("\nChecking dependencies:")

    for package, purpose in DEPENDENCIES.items():
        try:
            module = importlib.import_module(package)
        except ImportError:
            print(f"[MISSING] {package} - {purpose} unavailable")
            continue

        version = getattr(module, "__version__", "unknown")
        print(f"[OK] {package} ({version}) - {purpose} ready")
        loaded[package] = module

    return loaded


def compare_dependency_managers(dependencies: dict[str, object]) -> None:
    print("\nDependency management comparison:")
    print(f"Python executable: {sys.executable}")

    print("\nPackage status:")
    for package in DEPENDENCIES:
        if package in dependencies:
            module = dependencies[package]
            version = getattr(module, "__version__", "unknown")
            print(f"  {package}: installed (version {version})")
        else:
            print(f"  {package}: NOT INSTALLED")

    print("\npip:")
    print("  Uses requirements.txt")
    print("  python -m pip install -r requirements.txt")

    print("\nPoetry:")
    print("  Uses pyproject.toml and poetry.lock")
    print("  poetry install")


def generate_matrix_data(numpy: object, points: int = 1000) -> object:
    generator = numpy.random.default_rng(42)
    return generator.integers(low=0, high=101, size=points)


def analyze_matrix_data(pandas: object, data: object) -> object:
    matrix_data = pandas.DataFrame(data, columns=["matrix_signal"])
    signal = matrix_data["matrix_signal"]

    print(f"Processing {len(matrix_data)} data points...")
    print("\nStatistical results:")
    print(f"Mean: {signal.mean():.2f}")
    print(f"Maximum: {signal.max()}")
    print(f"Minimum: {signal.min()}")

    return matrix_data


def create_visualization(matplotlib: object, matrix_data: object) -> None:
    matplotlib.use("Agg")

    pyplot = importlib.import_module("matplotlib.pyplot")

    print("\nGenerating visualization...")

    figure, axis = getattr(pyplot, "subplots")(figsize=(10, 6))

    axis.hist(matrix_data["matrix_signal"], bins=20, edgecolor="black")
    axis.set_title("Matrix Signal Distribution")
    axis.set_xlabel("Signal Value")
    axis.set_ylabel("Frequency")

    figure.tight_layout()
    figure.savefig("matrix_analysis.png")
    pyplot.close(figure)


def main() -> None:
    dependencies = load_dependencies()
    compare_dependency_managers(dependencies)

    if len(dependencies) != len(DEPENDENCIES):
        sys.exit(1)

    try:
        print("\nAnalyzing Matrix data...")

        data = generate_matrix_data(dependencies["numpy"])

        matrix_data = analyze_matrix_data(
            dependencies["pandas"],
            data
        )

        create_visualization(
            dependencies["matplotlib"],
            matrix_data
        )

        print("\nAnalysis complete!")
        print("Results saved to: matrix_analysis.png")

    except (OSError, ValueError, ImportError) as error:
        print(f"\nERROR: Matrix analysis failed: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
