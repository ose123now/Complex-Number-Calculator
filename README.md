# Complex Number Calculator

A simple command line calculator for working with complex numbers. It converts between polar and Cartesian form, raises complex numbers (in polar form) to any power, and converts to exponential form.

## Features

- **Polar to Cartesian** conversion (option `a`)
- **Cartesian to Polar** conversion (option `b`)
- **Power operations** on complex numbers in polar form (option `c`)
- **Exponential form** conversion from either polar or Cartesian input (option `d`)

## How it works

The program runs in a loop, showing a menu of options. You type a letter to pick an operation, then follow the prompts to enter your values. Type `exit` at any time to quit.

## Usage

Run the calculator from the terminal:

```bash
python complex_calculator.py
```

Example session:

```
Enter "a" to convert from polar form to cartesian form of complex numbers
Enter "b" to convert from cartesian form of complex numbers to polar form
Enter "c" to calculate any power operation of polar forms
Enter "d" to convert from cartesian or polar form to exponential form of polar forms
Enter "exit" to quit the program
> a
Enter the value of r: 5
Enter the angle in degrees: 30
z = 4.33 + j2.5
```

## Project structure

```
complex-number-calculator/
├── complex_calculator.py   # Main program loop and menu
├── functions.py            # All calculation and display helper functions
└── README.md
```

## Requirements

- Python 3.x (standard library only, no external packages needed)

## Author

Built by Ose as a practice project for working with complex numbers and modular Python code.
