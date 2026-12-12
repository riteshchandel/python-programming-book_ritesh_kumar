# Python Programming – Programs, Outputs and Data Files

Companion code for the textbook **Python Programming – From Fundamentals to Advanced Programming and Software Development** by **Dr. Ritesh Kumar**, Associate Professor, Dr. Akhilesh Das Gupta Institute of Professional Studies (ADGIPS), New Delhi.

The repository holds every program printed in the book (631 programs), arranged chapter by chapter, together with the output printed in the book and the data files the programs read. All programs were run on Python 3.13; the outputs in the `outputs` folders are the ones shown in the book.

## Getting started

```bash
git clone https://github.com/riteshchandel/python-programming-book_dr_ritesh.git
cd python-programming-book
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cd chapter05_functions_and_parameter_passing
python program_05_01_defining_a_function_and_calling_it_twice.py
```

Python 3.10 or later is needed (3.13 recommended). Chapters 1–15 use only the standard library; Chapter 16 also uses NumPy, and the tools in `requirements.txt` are used in Chapters 15 and 16.

## Chapters

### Part I – Python Fundamentals and Programming Constructs

| Chapter | Title | Programs |
|---|---|---|
| 1 | [Introduction to Python Programming](chapter01_introduction_to_python_programming/README.md) | 36 |
| 2 | [Python Language Fundamentals and Data Types](chapter02_python_language_fundamentals_and_data_ty/README.md) | 54 |
| 3 | [Operators, Expressions and Input/Output](chapter03_operators_expressions_and_input_output/README.md) | 44 |
| 4 | [Control Flow, Iteration and Comprehensions](chapter04_control_flow_iteration_and_comprehension/README.md) | 54 |

### Part II – Functions, Functional Programming and Modular Development

| Chapter | Title | Programs |
|---|---|---|
| 5 | [Functions and Parameter Passing](chapter05_functions_and_parameter_passing/README.md) | 39 |
| 6 | [Functional Programming in Python](chapter06_functional_programming_in_python/README.md) | 45 |
| 7 | [Decorators, Generators and Iterators](chapter07_decorators_generators_and_iterators/README.md) | 43 |
| 8 | [Modules, Packages and Built-in Collections](chapter08_modules_packages_and_built_in_collection/README.md) | 41 |

### Part III – Object-Oriented Programming and Exception Handling

| Chapter | Title | Programs |
|---|---|---|
| 9 | [Classes, Objects and Encapsulation](chapter09_classes_objects_and_encapsulation/README.md) | 40 |
| 10 | [Inheritance, Polymorphism and Advanced OOP](chapter10_inheritance_polymorphism_and_advanced_oo/README.md) | 37 |
| 11 | [Exception Handling and Custom Exceptions](chapter11_exception_handling_and_custom_exceptions/README.md) | 43 |
| 12 | [File Handling and Data Processing](chapter12_file_handling_and_data_processing/README.md) | 40 |

### Part IV – Data Structures, Algorithms and Python Software Development

| Chapter | Title | Programs |
|---|---|---|
| 13 | [Modeling Data Structures Using Python](chapter13_modeling_data_structures_using_python/README.md) | 34 |
| 14 | [Trees, Searching and Sorting Algorithms](chapter14_trees_searching_and_sorting_algorithms/README.md) | 33 |
| 15 | [Algorithm Analysis, Profiling and Software Testing](chapter15_algorithm_analysis_profiling_and_softwar/README.md) | 26 |
| 16 | [NumPy, Persistence and Python Project Development](chapter16_numpy_persistence_and_python_project_dev/README.md) | 22 |

## How the files are named

- `program_05_12_<topic>.py` is Program 5.12 in the book.
- `outputs/output_05_10_<topic>.txt` is the output printed after it (outputs have their own numbering in the book).
- A sub-folder such as `program_08_01_.../` holds a program made of several files; run the file listed in the chapter README.
- Files ending in `_shell.txt`, `_repl.txt`, or `.txt` where identified as command demonstrations are terminal or interactive-shell instructions to be typed, not Python scripts to run. `.c` and `.java` files in Chapter 1 are comparison examples in other languages.

## Notes on running the programs

- Timings, memory addresses and object ids depend on the computer, so measured values will differ a little from the book.
- Some programs wait for keyboard input or need command-line arguments; the chapter README marks them.
- A few programs stop with an error on purpose to show what the error looks like; these are marked too.

## Licence

The code is released under the MIT Licence (see `LICENSE`). The book text and figures are not part of this repository.
