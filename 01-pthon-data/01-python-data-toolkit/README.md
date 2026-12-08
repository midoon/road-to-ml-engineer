# Python Data Toolkit

A lightweight command-line application built with Python for reading, inspecting, and sampling structured datasets.

This project is part of **Phase 1 — Project 1** in my Machine Learning Engineer learning path. Its purpose is to build a practical foundation in Python data processing before moving into machine learning workflows.

## Overview

Python Data Toolkit provides a simple CLI for working with CSV and JSON datasets.

Instead of manually opening datasets in spreadsheet applications, this tool allows users to inspect dataset structure and retrieve random samples directly from the terminal.

### Current Features

- Read CSV files using Pandas
- Read JSON files using Pandas
- Validate file paths before processing
- Detect file extensions
- Inspect dataset structure and statistics
- Display column names and data types
- Count missing values in each column
- Count unique values in each column
- Retrieve random samples from datasets
- Use a random seed for reproducible sampling
- Execute commands through a CLI interface using `argparse`

### Learning Objectives

This project is designed to practice:

- Python modules and packages
- Functions and separation of responsibilities
- File handling with `pathlib`
- Exception handling and input validation
- Data processing with Pandas
- CLI development with `argparse`
- Reproducible data sampling
- Basic project organization and Git workflow

## Tech Stack

| Technology | Purpose                        |
| ---------- | ------------------------------ |
| Python     | Main programming language      |
| Pandas     | Dataset loading and processing |
| Argparse   | Command-line interface         |
| Pathlib    | File path handling             |

## Project Structure

```text
01-python-data-toolkit/
├── data_toolkit/
│   ├── __init__.py
│   ├── cli.py
│   ├── readers.py
│   ├── inspection.py
│   ├── sampling.py
│   └── converters.py
├── tests/
│   └── __init__.py
├── sample_data/
│   ├── student.csv
│   └── student.json
├── .gitignore
├── README.md
└── requirements.txt
```

### Module Responsibilities

| Module          | Responsibility                                            |
| --------------- | --------------------------------------------------------- |
| `cli.py`        | CLI argument parsing and application flow                 |
| `readers.py`    | File validation, extension detection, and dataset loading |
| `inspection.py` | Dataset inspection and statistics                         |
| `sampling.py`   | Random dataset sampling                                   |
| `converters.py` | Dataset format conversion                                 |
| `tests/`        | Unit and integration tests                                |

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd 01-python-data-toolkit
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run the application from the project root directory.

```bash
python -m data_toolkit.cli <command> <file> [options]
```

### Inspect a Dataset

Inspect a CSV dataset:

```bash
python -m data_toolkit.cli inspect sample_data/student.csv
```

Inspect a JSON dataset:

```bash
python -m data_toolkit.cli inspect sample_data/student.json
```

The inspection command displays information such as:

- Number of rows
- Number of columns
- Column names
- Data types
- Missing values
- Unique values per column

### Sample a Dataset

Retrieve five random rows from a CSV dataset:

```bash
python -m data_toolkit.cli sample sample_data/student.csv
```

Specify the number of rows:

```bash
python -m data_toolkit.cli sample sample_data/student.csv --rows 2
```

Use the short alias:

```bash
python -m data_toolkit.cli sample sample_data/student.csv -n 2
```

Specify a random seed:

```bash
python -m data_toolkit.cli sample sample_data/student.csv --rows 2 --seed 10
```

Using the same seed with the same dataset and sampling parameters produces a reproducible sample.

### Enable Verbose Output

Display additional information about the file being processed:

```bash
python -m data_toolkit.cli inspect sample_data/student.csv --verbose
```

## CLI Options

| Argument       | Type       | Description                               |
| -------------- | ---------- | ----------------------------------------- |
| `command`      | Positional | Command to execute: `inspect` or `sample` |
| `file`         | Positional | Path to the input dataset                 |
| `--rows`, `-n` | Integer    | Number of rows to sample                  |
| `--seed`       | Integer    | Random seed for reproducible sampling     |
| `--verbose`    | Flag       | Display additional information            |

## Development Status

**Phase 1 — Project 1: Python Data Toolkit**

This project is being developed incrementally as part of a project-based Machine Learning Engineer learning path.

The current focus is on building reliable Python data-processing fundamentals before introducing more advanced data engineering and machine learning concepts.

## License

This project is intended for personal learning and experimentation.
