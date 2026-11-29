# Instructor Grade Management System

A command-line Python program that displays students grouped by class, accepts assignment grades for each student, and calculates an average from the accepted scores.

This project preserves the original Python code and illustrates the use of nested `for` loops, a `while` loop, `break`, `continue`, lists, conditional statements, and numeric calculations.

## Features

- Organizes four example students into two classes using nested lists.
- Displays the class number and each student's name.
- Repeatedly prompts for assignment grades until the instructor enters `done` (case-insensitive).
- Rejects numeric scores outside the range 0–100 and asks for another entry.
- Calculates the arithmetic mean of the accepted grades for each student.
- Reports when no grades were entered for a student.

## Run the program

Requires Python 3.6 or later. No third-party packages are needed.

From this directory, run:

```bash
python grade_management.py
```

When prompted, enter numeric scores such as `85`, `91.5`, and `100`. Type `done` to finish entering grades for the current student and move to the next student.

## Example

```text
Class: 1
Alice
Ben
Beginning to calculate grade for Alice
Please enter assignment grade for Alice or 'done' to complete grading: 80
Please enter assignment grade for Alice or 'done' to complete grading: 90
Please enter assignment grade for Alice or 'done' to complete grading: done
Alice has a class average of 85.0 after completing 2 assignments.
```

The program then continues for Ben, Chloe, and David.

## How it works

1. The outer `for` loop iterates over each class.
2. An inner `for` loop displays each name in that class.
3. Another `for` loop visits each student to collect grades.
4. A `while True` loop continues accepting grades until `done` is entered (`break`).
5. Out-of-range numeric grades are skipped with `continue`.
6. Valid scores are summed and counted; their arithmetic mean is displayed.

## Current limitations

This README describes the original implementation without changing its behavior:

- The class and student lists are hard-coded.
- Entering nonnumeric text other than `done` raises a `ValueError` because the input is converted directly to `float`.
- Results are printed to the terminal, not saved to a file or database.
- All accepted assignments contribute equally to the average.

**Data note:** The names in this example are fictional sample names. Do not publish actual student grades or identifying information.
