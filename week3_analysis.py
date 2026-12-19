import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Libraries imported successfully!")
# Load the dataset
df = pd.read_csv("data.csv")

print("\nDataset loaded successfully!")
print(df)
# Display first five rows
print("\nFirst 5 rows:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
df.info()

# Display statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Display number of rows and columns
print("\nDataset Shape:")
print(df.shape)
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())
# Remove duplicate records
df = df.drop_duplicates()

# Fill missing Calories with the mean
df["Calories"] = df["Calories"].fillna(df["Calories"].mean())

print("\nMissing values after filling Calories:")
print(df.isnull().sum())
# Clean and standardise Date column
df["Date"] = df["Date"].astype("string").str.replace("'", "", regex=False)

df["Date"] = pd.to_datetime(df["Date"], format="mixed", errors="coerce")

print("\nCleaned Date column:")
print(df["Date"])
# Fill missing Date
df["Date"] = df["Date"].fillna(pd.Timestamp("2020-12-22"))

print("\nMissing values after filling Date:")
print(df.isnull().sum())
# Check the unusual Duration record
print("\nRecord with Duration greater than 100:")
print(df[df["Duration"] > 100])
# Correct the unusual Duration value
df.loc[df["Duration"] == 450, "Duration"] = 45

print("\nDuration values after correction:")
print(df["Duration"].value_counts().sort_index())
# Basic Data Analysis

print("\nAverage Values:")
print(df[["Duration", "Pulse", "Maxpulse", "Calories"]].mean())

print("\nMaximum Values:")
print(df[["Duration", "Pulse", "Maxpulse", "Calories"]].max())

print("\nMinimum Values:")
print(df[["Duration", "Pulse", "Maxpulse", "Calories"]].min())
# Filter records where Calories are greater than 300

print("\nWorkouts with Calories greater than 300:")
high_calorie = df[df["Calories"] > 300]
print(high_calorie)
# Average Calories by Workout Duration

print("\nAverage Calories by Workout Duration:")
duration_analysis = df.groupby("Duration")["Calories"].mean()
print(duration_analysis)
# Bar Chart - Average Calories by Duration

plt.figure(figsize=(8, 5))

duration_analysis.plot(kind="bar")

plt.title("Average Calories Burned by Workout Duration")
plt.xlabel("Workout Duration (Minutes)")
plt.ylabel("Average Calories Burned")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()
# Scatter Plot using Seaborn

plt.figure(figsize=(8, 5))

sns.scatterplot(data=df, x="Pulse", y="Calories")

plt.title("Relationship Between Pulse and Calories")
plt.xlabel("Pulse")
plt.ylabel("Calories Burned")

plt.tight_layout()
plt.show()
# Export cleaned dataset to CSV

df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned dataset exported successfully!")
# Final Dataset Verification

print("\nFinal Dataset Shape:")
print(df.shape)

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nRemaining Duplicate Records:")
print(df.duplicated().sum())