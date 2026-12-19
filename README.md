# Week 3 – Python Data Analysis

## Project Overview
This project focuses on analysing a workout dataset using Python. It includes data cleaning, exploratory data analysis, statistical calculations, and data visualisation.

## Technologies Used
- Python
- Pandas
- Matplotlib
- Seaborn
- VS Code

## Dataset Description
The dataset contains workout information with the following columns:

- Duration
- Date
- Pulse
- Maxpulse
- Calories

## Data Cleaning
The following operations were performed:

- Identified and removed duplicate records.
- Handled missing Calories values using the column mean.
- Standardised and converted the Date column into datetime format.
- Filled the missing date with 22 December 2020, based on the date sequence.
- Corrected an unusual Duration value of 450 to 45, assuming it was a data-entry error.

## Data Analysis
- Calculated mean, maximum, and minimum values.
- Filtered workout records with more than 300 calories.
- Calculated average calories burned for each workout duration.

## Data Visualisation
Two visualisations were created:

1. Average Calories Burned by Workout Duration – Bar Chart.
2. Relationship Between Pulse and Calories – Scatter Plot.

## Final Results
- Final dataset: 31 rows and 5 columns.
- Missing values: 0.
- Duplicate records: 0.
- Cleaned dataset exported as `cleaned_data.csv`.

## Project Files
- `data.csv` – Original dataset.
- `week3_analysis.py` – Python analysis script.
- `cleaned_data.csv` – Cleaned dataset.
- `calories_by_duration.png` – Bar chart.
- `pulse_vs_calories.png` – Scatter plot.
- `README.md` – Project documentation.

## How to Run
1. Install the required libraries:

   `pip install pandas matplotlib seaborn`

2. Run the Python script:

   `py week3_analysis.py`

## Conclusion
This project provided practical experience in data cleaning, data manipulation, statistical analysis, and visualisation using Python libraries.