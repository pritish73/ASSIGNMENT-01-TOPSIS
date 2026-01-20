# Assignment 01 - TOPSIS

- **Course:** UCS654 — Predictive Analytics using Statistics
- **Assignment:** TOPSIS (Assignment-01)
- **Author:** Pritish Dutta
- **Roll No:** 102303473
---

## Overview
This repository has a complete version of the **TOPSIS (Technique for Order Preference by Similarity to Ideal Solution)** algorithm made in Python.
TOPSIS is a method used to choose the best option from a list by comparing how close each option is to the best possible outcome and how far it is from the worst one.
It is often used in situations where you need to make decisions based on several different factors at the same time.

---

## Repository Structure

- Part-1 → Implementation of TOPSIS using the command line
- Part-2 → Distribution of TOPSIS as a Python package on PyPI
- Part-3 → Web application using Flask and email service

---

## Web Application (Part-III)
A simple and easy-to-use web interface has been created to run TOPSIS directly in a browser.
Users can:
- Upload a CSV file
- Set the weights and impacts for each factor
- Get the ranked results sent to their email
**Live Application:**
https://topsis-web-tq51.onrender.com/

---

## PyPI Package (Part-II)
The TOPSIS implementation is also available as a Python package on PyPI:
**Package:** `Topsis-pritish-102303473`
**PyPI Link:** https://pypi.org/project/Topsis-pritish-102303473/1.0.3/

### Installation
```bash
pip install Topsis-pritish-102303473
```

## Command Line Usage
After installing the package, you can run TOPSIS directly from the terminal:
```bash
topsis <weights> <impacts>
```
**Example:**
```bash
topsis sample.csv "1,1,1,1" "+,+,-,+" result.csv
```
