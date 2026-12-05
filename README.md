# 42 Python Modules

A collection of Python exercises completed as part of the 42 Python curriculum.
Each `python_XX` directory is an independent module covering a progressively
more advanced topic.

## Modules

| Module | Topic | Highlights |
| --- | --- | --- |
| [`python_00`](python_00) | Python basics | Functions, variables, arithmetic, loops, recursion, and type hints |
| [`python_01`](python_01) | Object-oriented programming | Classes, inheritance, encapsulation, class methods, and garden models |
| [`python_02`](python_02) | Exceptions | Built-in and custom exceptions, error handling, and `finally` |
| [`python_03`](python_03) | Data structures | Lists, tuples, dictionaries, sets, comprehensions, and streams |
| [`python_04`](python_04) | File handling | Reading, writing, streams, and simple archive operations |
| [`python_05`](python_05) | Data processing | Abstract processors, protocols, plugins, and data pipelines |
| [`python_06`](python_06) | Modules and packages | Imports, package structure, relative imports, and alchemy examples |
| [`python_07`](python_07) | OOP design patterns | Factories, strategies, capabilities, and tournament battles |
| [`python_08`](python_08) | Python environments | Virtual environments, package management, and environment variables |
| [`python_09`](python_09) | Pydantic validation | Typed models, field constraints, enums, and model validators |
| [`python_10`](python_10) | Functional Python | Lambdas, `map`, `filter`, `functools`, scope, and decorators |

## Requirements

- Python 3.10 or newer
- Optional third-party packages:
  - `numpy`, `pandas`, and `matplotlib` for matrix-loading exercises
  - `python-dotenv` for environment-variable loading
  - `pydantic` 2.x for Pydantic model exercises

## Running an Exercise

Most exercises are standalone scripts. Run a file from the repository root:

```bash
python3 python_00/ex0/ft_hello_garden.py
python3 python_01/ex6/ft_garden_analytics.py
python3 python_10/ex4/decorator_mastery.py
```

Module 00 also includes an interactive exercise runner:

```bash
cd python_00
python3 main.py
```

Run module 06 scripts from the module directory so package imports resolve
correctly:

```bash
cd python_06
python3 ft_transmutation_0.py
```

Run module 07's tournament demo from the module directory:

```bash
cd python_07
python3 tournament.py
```

## Module 08 Setup

The matrix-loading example uses a local virtual environment and package
configuration:

```bash
cd python_08/ex1
python3 -m venv matrix_env
source matrix_env/bin/activate
pip install -r requirements.txt
python3 loading.py
```

For the configuration exercise:

```bash
cd python_08/ex2
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python3 oracle.py
```

Update `.env` with your own values before running the exercise. Do not commit
real secrets or API keys.

## Module 09 Setup

Install Pydantic, then run one of the standalone validation examples:

```bash
python3 -m pip install pydantic
python3 python_09/ex0/space_station.py
python3 python_09/ex1/alien_contact.py
python3 python_09/ex2/space_crew.py
```

## Repository Layout

```text
python_modules/
├── python_00/  # Python basics
├── python_01/  # Classes and inheritance
├── python_02/  # Exceptions
├── python_03/  # Data structures
├── python_04/  # File operations
├── python_05/  # Data processing
├── python_06/  # Packages and imports
├── python_07/  # OOP design patterns
├── python_08/  # Environments and configuration
├── python_09/  # Pydantic validation
└── python_10/  # Functional programming and decorators
```

## Conventions

- Exercises are organized by module (`python_XX`) and exercise (`exX`) when
  applicable.
- Scripts use `#!/usr/bin/env python3` and commonly expose a `main()` entry
  point.
- Many scripts are demos and can be run directly without a test framework.
