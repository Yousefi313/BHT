# Mini-Project: Robust CSV/Log Micro-ETL Pipeline

## 📌 Project Overview
In Data Engineering, one of the most fundamental tasks is building **ETL (Extract, Transform, Load)** pipelines. Raw data coming from external systems is often messy—containing missing values, formatting issues, blank lines, or corrupted records.

This project challenges you to build a fault-tolerant micro-ETL pipeline in Python that ingests messy raw data, cleans and validates it without crashing on bad records, and outputs structured, clean data alongside an execution summary report.

---

## 🎯 Core Concepts Applied

| Concept | How It Is Used in This Project |
| :--- | :--- |
| **File I/O** | Reading raw `.csv` or `.txt` files line-by-line using context managers (`with open(...)`) and writing processed data to clean output files and error logs. |
| **Object-Oriented Programming (OOP)** | Encapsulating responsibilities into dedicated classes (e.g., `DataValidator`, `DataTransformer`, `ETLPipeline`) to keep the codebase modular, reusable, and scalable. |
| **Custom Exceptions** | Creating domain-specific errors (e.g., `EmptyFileError`, `InvalidRecordError`, `MissingFieldError`) to catch and isolate corrupted rows while allowing the pipeline to continue processing valid data. |
| **Functions & Comprehensions** | Writing clean, single-purpose helper functions for string cleaning, whitespace stripping, type casting, and filtering blank lines. |

---

## ⚙️ How the Pipeline Works (Step-by-Step)

### 1. Extract
* Open the raw input file (e.g., `raw_transactions.csv` or `server_logs.txt`).
* Verify that the file exists and is not empty. If it is empty, raise a custom `EmptyFileError`.
* Skip empty/whitespace-only lines during ingestion.

### 2. Transform & Validate
* Iterate through each extracted record inside a `try...except` block.
* **Clean**: Strip extra spaces, normalize text casing, and standardize date/number formats.
* **Validate**: Check business rules (e.g., *Is the email valid? Is the transaction amount a positive number? Are all required columns present?*).
* **Handle Errors**: If a record fails validation, raise a custom `InvalidRecordError`. Catch this exception to log the bad row into a `rejected_records.log` file and increment a failure counter—**without stopping the pipeline**.

### 3. Load
* Write all validated, clean records to a structured output file (`clean_output.csv` or `clean_output.json`).
* Print or save a final pipeline summary report showing:
  * Total rows read
  * Successfully processed rows
  * Rejected/corrupted rows

---

## 🏗️ Project Architecture

Organize your project using a clean, modular directory structure:

```text
micro-etl-pipeline/
│
├── data/
│   ├── input/
│   │   └── raw_data.csv          # Messy input dataset (with intentional errors/blank lines)
│   └── output/
│       ├── clean_data.csv        # Validated and cleaned records
│       └── error_log.txt         # Log of rejected rows and why they failed
│
├── src/
│   ├── __init__.py
│   ├── exceptions.py             # Custom exception classes (EmptyFileError, InvalidRecordError)
│   ├── validators.py             # Validation rules and helper functions
│   └── pipeline.py               # Main ETLPipeline class orchestrating Extract, Transform, Load
│
├── main.py                       # Entry point script to configure and run the pipeline
└── README.md                     # Documentation explaining how to run your project
```

---

## 🚀 Suggested Milestones (Step-by-Step Build Plan)

1. **Create Sample Dirty Data**: Manually create `raw_data.csv` with 10–15 rows. Include valid rows, blank lines, missing values, and invalid data types (e.g., text where a number should be).
2. **Define Custom Exceptions**: Build `exceptions.py` with `PipelineError` (base class), `EmptyFileError`, and `InvalidRecordError`.
3. **Build the Validator**: Create functions or a `RecordValidator` class in `validators.py` that takes a single row, cleans it, and raises `InvalidRecordError` if rules are violated.
4. **Build the Pipeline Class**: Create `ETLPipeline` in `pipeline.py` with `.extract()`, `.transform()`, `.load()`, and `.run()` methods.
5. **Run & Verify**: Execute `main.py` and verify that `clean_data.csv` contains only valid records while `error_log.txt` accurately explains why the bad rows were skipped.