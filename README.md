# Python File Handling Exercises

This repository contains a collection of Python exercises focused on **working with files**, processing data, writing results to files, and generating simple visualizations.

The goal of this project is to practice the fundamentals of Python while learning how to work with real data stored in files.

---

## 📚 What We Will Learn

Through these exercises, we will practice:

- Python basics and scripts
- Reading files with Python
- Writing data to files
- Working with lists
- Converting strings to numbers
- Using `float`
- Loops and conditions
- Calculating averages
- Formatting numbers
- Working with Python modules
- Using `math`
- Using `matplotlib`
- Creating virtual environments with `venv`
- Running Python programs from the terminal

---

# 🐍 Getting Started with Python

## 1. Install Python

First, make sure Python is installed on your computer.

You can check your Python installation with:

```bash
python --version
```

On some systems, especially Linux and macOS, you may need:

```bash
python3 --version
```

You should get something similar to:

```text
Python 3.x.x
```

If Python is not installed, download it from the official Python website:

https://www.python.org/downloads/

---

# 📦 Create a Virtual Environment

It is a good practice to use a **virtual environment** for Python projects.

A virtual environment creates an isolated Python environment specifically for your project.

This means that the libraries installed for this project will not interfere with other Python projects on your computer.

## Create the virtual environment

From the root of the repository, run:

```bash
python -m venv .venv
```

Or, if your system uses `python3`:

```bash
python3 -m venv .venv
```

This creates a directory called:

```text
.venv/
```

The `.venv` directory contains the isolated Python environment.

---

## Activate the Virtual Environment

### Windows

For Command Prompt:

```bash
.venv\Scripts\activate
```

For PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

### Linux / macOS

```bash
source .venv/bin/activate
```

After activation, your terminal should show something similar to:

```text
(.venv) $
```

This means that the virtual environment is active.

---

## Deactivate the Virtual Environment

When you finish working on the project, you can leave the virtual environment with:

```bash
deactivate
```

You can activate it again whenever you return to the project.

---

# 📚 Install the Required Library

Most of the exercises use only Python's standard library.

However, the **spiral visualization exercise** uses `matplotlib`.

Install it with:

```bash
pip install matplotlib
```

You can verify the installation with:

```bash
pip show matplotlib
```

It is recommended to install it while your `.venv` environment is activated.

---

# 📄 Project Structure

The structure for this repository is:

```text
.
├── 1.moyenne.py
├── 2.admis_recale.py
├── 3.spirale.py
├── notes.txt
├── notes2.txt
├── spirale.dat
├── spirale.png
├── requirements.txt
└── README.md
```

The `.venv/` directory should normally **not be committed to Git**.

Add it to `.gitignore`:

```gitignore
.venv/
__pycache__/
*.pyc
```

---

# 📦 Requirements

The project uses `matplotlib` for visualizing the spiral.

You can create a `requirements.txt` file containing:

```text
matplotlib
```

Then install all project dependencies with:

```bash
pip install -r requirements.txt
```

This is useful when another developer clones the repository and wants to install everything needed for the project.

---

# ▶️ Running the Exercises

Python programs can be executed from the terminal.

For example:

```bash
python 1.moyenne.py
```

or:

```bash
python3 1.moyenne.py
```

For the spiral:

```bash
python spirale.py
```

Make sure you are in the project directory before running the scripts.

---

# 📝 Exercises

## 1. Moyenne des notes

### Objective

The first exercise works with a file called:

```text
notes.txt
```

The file contains student grades, with **one grade per line**.

For example:

```text
13.5
17
9.5
12
15
```

The objective is to write a Python script that:

1. Opens the file.
2. Reads each line.
3. Converts each grade from a string to a `float`.
4. Stores the grades in a list.
5. Calculates the average.
6. Displays the average with two decimal places.

### What this exercise teaches

This exercise introduces the basics of **file reading**.

When Python reads a file, the values are initially strings. Therefore, we need to convert them.

You will also practice working with lists and calculating values from a collection of data.

The exercise can be summarized as:

```text
notes.txt
   ↓
Read lines
   ↓
Convert strings to floats
   ↓
Store in a list
   ↓
Calculate average
   ↓
Display result
```

---

# 2. Admis or recalé

### Objective

The second exercise continues working with `notes.txt`.

Instead of only calculating the average, the program must analyze every grade and determine whether the student is:

- **admis** — accepted, when the grade is greater than or equal to `10`
- **recalé** — failed, when the grade is less than `10`

The result must be written to a new file:

```text
notes2.txt
```

For example:

```text
13.5 admis
17.0 admis
9.5 recalé
```

### What this exercise teaches

This exercise introduces **conditional logic combined with file writing**.

The program needs to make a decision for every grade:

```text
Is the grade >= 10?
       |
   ┌───┴───┐
   Yes     No
   ↓       ↓
admis    recalé
```

You will practice:

- Reading files
- Writing files
- `if` / `else`
- Comparing numbers
- Formatting floating-point numbers
- Processing data line by line

You will also learn that Python can open a file in different modes, such as reading and writing.

---

# 3. Spirale

### Objective

The third exercise is more advanced.

The goal is to generate the Cartesian coordinates of a **two-dimensional spiral**.

The program will progressively change:

- the **angle**
- the **radius**

Using these values, you can calculate the coordinates of each point with:

```text
x = r * cos(angle)
y = r * sin(angle)
```

Python's `math` module provides the required mathematical functions.

First, import it:

```python
import math
```

You can then use:

```python
math.sin()
math.cos()
math.pi
```

For example:

```python
math.sin(0)
math.cos(0)
math.pi
```

---

## Generating the spiral

The program should progressively increase the angle and radius.

For every step, it calculates:

```text
x = r * cos(angle)
y = r * sin(angle)
```

The coordinates are then saved in:

```text
spirale.dat
```

The file contains one `(x, y)` coordinate pair per line.

For example:

```text
   0.50000    0.00000
   0.59700    0.05990
   0.68605    0.13907
   0.76427    0.23642
```

The coordinates should be formatted with **5 digits after the decimal point**.

---

# 📊 Visualizing the Spiral

Once `spirale.dat` has been generated, `matplotlib` can be used to visualize the coordinates.

The general process is:

```text
spirale.py
    ↓
Calculate coordinates
    ↓
spirale.dat
    ↓
Read coordinates
    ↓
matplotlib
    ↓
spirale.png
```

The visualization uses:

```python
import matplotlib.pyplot as plt
```

The program reads the two columns from `spirale.dat`, stores them in two lists, and then plots them.

The resulting image is saved as:

```text
spirale.png
```

---

# 🔬 Experimenting With the Spiral

One of the most interesting parts of this exercise is experimenting with the parameters.

Try changing:

- The initial radius
- The radius increment
- The initial angle
- The angle increment
- The maximum angle

Changing these values can produce completely different spiral shapes.

For example, increasing the radius more quickly will make the spiral expand faster.

This exercise is useful because it combines several Python concepts:

- Variables
- Loops
- Mathematical calculations
- Functions from modules
- File writing
- File reading
- Data formatting
- Data visualization

---

# 🧠 What This Project Is About

This project is mainly about learning how Python can work with **data stored in files**.

The exercises gradually increase in difficulty:

### Exercise 1 — Read and calculate

You learn how to read data and calculate an average.

### Exercise 2 — Read, process, and write

You learn how to process data and produce a new file.

### Exercise 3 — Calculate, save, and visualize

You combine Python programming, mathematics, file handling, and visualization.

---

# 🚀 Skills Practiced

By completing this project, you will have practiced important Python fundamentals:

```text
Python
 ├── Variables
 ├── Lists
 ├── Loops
 ├── Conditions
 ├── Float conversion
 ├── File reading
 ├── File writing
 ├── String formatting
 ├── Modules
 │    └── math
 └── External libraries
      └── matplotlib
```

These concepts are important foundations for larger Python projects.

---

# 🛠️ Useful Commands

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Linux/macOS:

```bash
source .venv/bin/activate
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run a Python script:

```bash
python script.py
```

Check installed packages:

```bash
pip list
```

Deactivate the environment:

```bash
deactivate
```

---

# 🎯 Goal of the Repository

The purpose of this repository is not just to complete the exercises.

It is a place to **practice Python development step by step**, understand how Python projects are structured, and become comfortable with the tools used in everyday Python development.
