
# Python Calculator with Automated Testing

## 📌 Project Overview

A simple Python calculator project developed to demonstrate Python programming, unit testing and Continuous Integration (CI).

The project implements a multiplication function and uses pytest to verify its correctness through multiple test cases.

## 🚀 Features

- Multiplication of positive numbers
- Multiplication of negative numbers
- Handling multiplication by zero
- Multiplication of two negative numbers
- Support for decimal numbers
- Automated testing using pytest
- Continuous Integration using GitHub Actions

## 🛠️ Technologies Used

- Python 3.11
- Pytest
- Git
- GitHub Actions

## 📂 Project Structure

```text
ci-test-lab/
├── .github/
│   └── workflows/
│       └── ci.yml
├── calculator.py
├── test_calculator.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/s251593571-commits/ci-test-lab.git
```

Navigate to the project directory:

```bash
cd ci-test-lab
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## 🧪 Running Automated Tests

Run the following command:

```bash
pytest -v
```

The test suite checks different multiplication scenarios, including positive numbers, negative numbers, zero and decimal values.

## ⚙️ Continuous Integration

This project uses GitHub Actions to automate testing.

Whenever code is pushed to the main branch, the workflow:

1. Checks out the repository.
2. Sets up Python 3.11.
3. Installs project dependencies.
4. Runs automated tests using pytest.

## 👨‍💻 Author

**Venghadanatha A/L Balakrishnan**

Data Science (Artificial Intelligence) Undergraduate  
Universiti Malaysia Perlis (UniMAP)

GitHub: https://github.com/s251593571-commits
