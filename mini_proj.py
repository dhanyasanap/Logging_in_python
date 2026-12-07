import csv

import pandas as pd
import logging
import os

data = [
["name","math","science","english"],
    ["Rahul",80,75,85],
    ["Amit",90,88,92],
    ["Priya",70,65,75],
    ["Sneha",85,80],
    ["Rohit",60,70,65]
]

with open("student.csv", "w",newline="") as fp:
    w = csv.writer(fp)
    w.writerows(data)

# Create logs folder
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="logs/student_analysis.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    logging.info("Student analysis project started")

    # Step 1: Load dataset
    df = pd.read_csv("student.csv")

    logging.info("Dataset loaded successfully")
    logging.info("Total records: %d", len(df))

    print("\nOriginal Dataset:")
    print(df)

    # Step 2: Check missing values
    missing = df.isnull().sum()

    if missing.any():
        logging.warning("Missing values detected")
        print("\nMissing Values:")
        print(missing)
    else:
        logging.info("No missing values found")

    # Step 3: Handle missing values
    df["science"] = df["science"].fillna(
        df["science"].mean()
    )

    logging.info("Missing values handled successfully")

    # Step 4: Calculate average marks
    subjects = ["math", "science", "english"]
    df["average"] = df[subjects].mean(axis=1)

    logging.info("Average marks calculated")

    # Step 5: Find topper
    topper = df.loc[df["average"].idxmax()]

    logging.info("Topper identified: %s", topper["name"])

    print("\nCleaned Dataset:")
    print(df)

    print("\nTopper:", topper["name"])
    print("Average Marks:", round(topper["average"], 2))

    # Step 6: Save output
    df.to_csv("student_result.csv", index=False)

    logging.info("Results saved successfully")
    logging.info("Project completed successfully")

except FileNotFoundError:
    logging.error("Dataset file not found")

except Exception:
    logging.exception("Unexpected error occurred")

