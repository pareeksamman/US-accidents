# ===============================
# Smart City Traffic & Accident Analysis
# ===============================

# 1. Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

# 2. Load Dataset
df = pd.read_csv("seaborn/US_Accidents_March23.csv.zip",nrows = 100000)  
print("Shape of dataset:", df.shape)
print(df.head())

# 3. Data Cleaning
# Convert time column
df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')

# Extract useful features
df['Year'] = df['Start_Time'].dt.year
df['Month'] = df['Start_Time'].dt.month
df['DayOfWeek'] = df['Start_Time'].dt.day_name()
df['Hour'] = df['Start_Time'].dt.hour

# Handle missing values (example: fill with mode)
if 'Weather_Condition' in df.columns:
    df['Weather_Condition'].fillna(df['Weather_Condition'].mode()[0], inplace=True)

# 4. Exploratory Data Analysis (EDA)

## Accidents per year
plt.figure(figsize=(10,5))
sns.countplot(x='Year', data=df, palette='coolwarm')
plt.title("Accidents per Year")
plt.show()

## Accidents per month
plt.figure(figsize=(12,6))
sns.countplot(x='Month', data=df, palette='viridis')
plt.title("Accidents per Month")
plt.show()

## Accidents by day of week
plt.figure(figsize=(10,5))
sns.countplot(x='DayOfWeek', data=df,
              order=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],
              palette='Set2')
plt.title("Accidents by Day of Week")
plt.show()

## Accidents by hour (rush hour analysis)
plt.figure(figsize=(12,6))
sns.countplot(x='Hour', data=df, palette='magma')
plt.title("Accidents by Hour of Day")
plt.show()

## Weather conditions during accidents
if 'Weather_Condition' in df.columns:
    top_weather = df['Weather_Condition'].value_counts().head(10)
    plt.figure(figsize=(12,6))
    sns.barplot(x=top_weather.index, y=top_weather.values, palette='coolwarm')
    plt.xticks(rotation=45)
    plt.title("Top 10 Weather Conditions During Accidents")
    plt.ylabel("Accident Count")
    plt.show()

# 5. Correlation Analysis (if severity column exists)
if 'Severity' in df.columns:
    plt.figure(figsize=(8,6))
    sns.boxplot(x='Severity', y='Hour', data=df, palette='Set1')
    plt.title("Accident Severity vs. Time of Day")
    plt.show()

# 6. Summary Printouts
print("🔹 Peak accident hours:", df['Hour'].value_counts().head(3).index.tolist())
print("🔹 Most accident-prone day:", df['DayOfWeek'].mode()[0])
if 'Weather_Condition' in df.columns:
    print("🔹 Most dangerous weather:", df['Weather_Condition'].mode()[0])

















