# Python Programming Projects

A collection of Python programs and computational experiments documenting my development in Python, from introductory programming to neural networks and numerical approximation. These projects complement my work in [MATLAB computational mathematics](https://github.com/pratherrachel/computational-mathematics-matlab).

The introductory projects preserve my original coursework where noted; the machine-learning projects contain organized versions of earlier neural-network experiments. This repository is a learning portfolio, not a set of production-ready applications.

## Project directory

| Project | Description | Python concepts and tools |
| --- | --- | --- |
| [01 — Cafe Order Calculator](01-cafe-order-calculator/) | Displays a cafe menu, accepts an order, and calculates the cost. | Dictionaries, loops, user input, arithmetic, validation |
| [02 — MNIST Digit Classification](02-mnist-digit-classification/) | Compares fully connected neural networks for handwritten-digit classification, with and without dropout. | NumPy, TensorFlow/Keras, image preprocessing, classification, model evaluation |
| [03 — Neural-Network Function Approximation](03-neural-network-function-approximation/) | Trains neural networks to approximate the sine function and compares predictions against the analytical function. | NumPy, TensorFlow/Keras, regression, mean squared error, Matplotlib |
| [04 — SmartFit Fitness Eligibility](04-smartfit-fitness-eligibility/) | Assigns an age-based fitness program and presents membership options using conditional logic. | Conditional statements, nested conditionals, logical operators, user input |
| [05 — Instructor Grade Management System](05-instructor-grade-management-system/) | Iterates through classes and students, collects assignment grades, and computes student averages. | Nested lists, nested `for` loops, `while` loops, `break`, `continue`, arithmetic |

## Repository structure

```text
python-programming-projects/
├── 01-cafe-order-calculator/
│   ├── cafe_order.py
│   └── README.md
├── 02-mnist-digit-classification/
│   ├── mnist_compare.py
│   └── README.md
├── 03-neural-network-function-approximation/
│   ├── sine_approximation.py
│   └── README.md
├── 04-smartfit-fitness-eligibility/
│   ├── smartfit.py
│   └── README.md
├── 05-instructor-grade-management-system/
│   ├── grade_management.py
│   └── README.md
├── .gitignore
├── requirements.txt
└── README.md
```

Each project folder has its own README with instructions and information about its behavior and limitations.

## Getting started

### Prerequisites

- A current Python installation compatible with the packages in `requirements.txt`.
- A terminal (such as PowerShell, Command Prompt, or a terminal within an IDE).
- Internet access may be needed the first time the MNIST dataset is downloaded.

The Cafe Order Calculator, SmartFit, and Instructor Grade Management System use only Python's standard library. The neural-network projects require NumPy, Matplotlib, and TensorFlow/Keras.

### Download the repository

On GitHub, select **Code → Download ZIP**, extract the files, and open a terminal in the extracted `python-programming-projects` directory. Alternatively, clone the repository with Git.

### Run an introductory project

From the repository's top-level directory, run any of the following:

```bash
python 01-cafe-order-calculator/cafe_order.py
python 04-smartfit-fitness-eligibility/smartfit.py
python 05-instructor-grade-management-system/grade_management.py
```

Each program prompts for input in the terminal.

### Run a machine-learning project

Create and activate a virtual environment if desired, then install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Run either experiment from the repository's top-level directory:

```bash
python 02-mnist-digit-classification/mnist_compare.py --epochs 5
python 03-neural-network-function-approximation/sine_approximation.py --epochs 100
```

The neural-network scripts produce plots in an `outputs/` directory relative to the working directory. Training times and results depend on the installed libraries and hardware.

## Project details

### 01 — Cafe Order Calculator

A command-line exercise involving a fixed menu and order totals. The repository version includes validation of menu-item and quantity input. It provides practice with dictionaries, loops, formatted strings, arithmetic, and user interaction.

### 02 — MNIST Digit Classification

A neural-network classification experiment using the MNIST dataset of handwritten digits. The project compares a dense baseline model with a model using 25% dropout. Images are normalized and flattened; a portion of the training data is used for validation, and the official test data is reserved for final evaluation. The scripts report evaluation metrics and generate training-history plots. No specific accuracy result is claimed without a verified execution.

### 03 — Neural-Network Function Approximation

A regression experiment investigating how a neural network approximates `sin(x)` over the interval from 0 to π. It compares a baseline network with one using 5% dropout and evaluates predictions against exact function values. The experiment concerns interpolation within that interval, not extrapolation beyond it.

### 04 — SmartFit Fitness Eligibility

**Original coursework, unchanged.** An interactive program that identifies Teen, Regular, or Senior fitness programs based on age; asks about medical conditions; and displays Basic or Premium membership choices. The Premium youth discount is *announced but not calculated* in the original implementation. Its medical-clearance criteria are fictional assignment logic, not healthcare guidance.

### 05 — Instructor Grade Management System

**Original coursework, unchanged.** A program using a list of classes and students. Nested loops display student names and collect numeric assignment grades until `done` is entered. Numeric values outside 0–100 are skipped, and each student's arithmetic average is reported. A student with no accepted grades receives a corresponding message.

## Current limitations and learning goals

- SmartFit and the Grade Management System intentionally retain their original introductory implementations rather than being refactored.
- The Grade Management System does not handle nonnumeric text other than `done`, and it does not save grades to a file.
- The SmartFit program does not re-prompt for all invalid entries or apply its announced Premium discount to the displayed price.
- The machine-learning experiments are educational demonstrations; results may vary across runs and environments, and repeated-run performance comparisons have not yet been documented.
- The projects do not process actual student records or real medical information. Use fictional inputs when demonstrating them publicly.

Possible future work includes automated testing, file-based data storage, comparing numerical methods across MATLAB and Python, and documenting reproducible machine-learning experiments.

## Related work

- [Computational Mathematics with MATLAB](https://github.com/pratherrachel/computational-mathematics-matlab) — MATLAB programming, numerical methods, modeling, and optimization projects.

## Notes

This repository documents learning and experimentation. Project-specific README files describe the implementation choices and limitations in more detail. Any data, scripts, or methods adapted from tutorials or other materials should be credited in the relevant project documentation.
