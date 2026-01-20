import sys
import pandas as pd
import numpy as np
import os

def topsis(inputFile, weights, impacts, outputFile):
    try:
        df = pd.read_csv(inputFile)
    except FileNotFoundError:
        print("Error: File Not Found")
        sys.exit()

    if df.shape[1] < 3:
        print("Error: Input file must contain three or more columns")
        sys.exit()

    data = df.iloc[:, 1:].copy()

    # Check numeric values
    if not np.issubdtype(data.dtypes.values[0], np.number):
        try:
            data = data.apply(pd.to_numeric)
        except:
            print("Error: From 2nd to last columns must be numeric")
            sys.exit()

    # Validate weights
    weights = weights.split(',')
    try:
        weights = list(map(float, weights))
    except:
        print("Error: Weights must be numeric and separated by comma")
        sys.exit()

    # Validate impacts
    impacts = impacts.split(',')
    for i in impacts:
        if i not in ['+', '-']:
            print("Error: Impacts must be '+' or '-' only")
            sys.exit()

    # Match sizes
    if len(weights) != data.shape[1] or len(impacts) != data.shape[1]:
        print("Error: Number of weights, impacts and columns must be same")
        sys.exit()

    # Step 1: Normalize
    norm = np.sqrt((data**2).sum())
    data = data / norm

    # Step 2: Multiply by weights
    data = data * weights

    # Step 3: Ideal best & worst
    ideal_best = []
    ideal_worst = []

    for i in range(data.shape[1]):
        if impacts[i] == '+':
            ideal_best.append(data.iloc[:, i].max())
            ideal_worst.append(data.iloc[:, i].min())
        else:
            ideal_best.append(data.iloc[:, i].min())
            ideal_worst.append(data.iloc[:, i].max())

    ideal_best = np.array(ideal_best)
    ideal_worst = np.array(ideal_worst)

    # Step 4: Euclidean distance
    dist_pos = np.sqrt(((data - ideal_best)**2).sum(axis=1))
    dist_neg = np.sqrt(((data - ideal_worst)**2).sum(axis=1))

    # Step 5: Score
    score = dist_neg / (dist_pos + dist_neg)
    df['Topsis Score'] = score
    df['Rank'] = score.rank(ascending=False).astype(int)
    df = df.sort_values('Rank')

    df.to_csv(outputFile, index=False)
    print(f"Output saved to {outputFile}")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print("Error: Incorrect number of parameters")
        print("Usage: python topsis.py <InputFile> <Weights> <Impacts> <OutputFile>")
        sys.exit()

    topsis(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
