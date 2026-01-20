# Assignment 01 - TOPSIS 

**Course:** UCS654 — Predictive Analytics using Statistics  
**Assignment:** TOPSIS (Assignment-01)  
**Author:** Pritish Dutta  
**Roll No:** 102303473

---

## 📘 Overview

This repository contains an end-to-end implementation of the **TOPSIS (Technique for Order Preference by Similarity to Ideal Solution)** algorithm using Python.

TOPSIS is a decision-making strategy used to rank alternatives based on how close they are to the ideal best outcome and how far they are from the worst. It is commonly applied in MCDM (Multi-Criteria Decision Making) scenarios where multiple factors must be weighed simultaneously.

---

## 📁Repository Structure
- Part-1  → CLI-based TOPSIS implementation
- Part-2  → PyPI package distribution
- Part-3  → Web application (Flask + Email service)

---

## 🌐 Web Application (Part-III)

A user-friendly web interface has been deployed for running TOPSIS directly through a browser. Users can:

- upload a CSV file
- specify weights and impacts
- receive ranked results via email

🔗 **Live Application:**  
https://topsis-web-tq51.onrender.com/

---

## 📦 PyPI Package (Part-II)

The TOPSIS implementation is also available as an installable Python package on PyPI:

📍 Package: `Topsis-pritish-102303473`  
📍 PyPI Link: https://pypi.org/project/Topsis-pritish-102303473/1.0.3/

### Installation
```bash
pip install Topsis-pritish-102303473
```

## 🛠 Command Line Usage

After installation, TOPSIS can be executed directly from the terminal:

```bash
topsis <inputFile> <weights> <impacts> <outputFile>
```
example
```
topsis sample.csv "1,1,1,1" "+,+,-,+" result.csv
```

