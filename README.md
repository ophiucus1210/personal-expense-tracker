# Personal Expense Tracker

A Python-based command-line application for recording, categorizing, and analyzing personal expenses.

## Features

- Record expenses with amount, category, and description.
- Input validation and exception handling.
- Automatic category normalization.
- Total and category-wise expenditure analysis.
- Average, median, maximum, and minimum expense calculations.
- Percentage-based spending breakdown.
- Identification of highest and lowest expenses, including tied values.
- 30 automated unit tests using pytest.

## Technologies Used

- Python
- pytest
- Python Statistics and Math libraries

## Getting Started

Install the testing dependency:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python exp_tracker.py
```

## Running Tests

```bash
python -m pytest test_expense_tracker.py -v
```

## Project Status

Under active development as a hands-on Python learning project inspired by Harvard's CS50P course.

## Upcoming Features

- Permanent CSV-based expense storage.
- Historical expense analysis.
- Object-oriented architecture.
- Improved command-line interface.