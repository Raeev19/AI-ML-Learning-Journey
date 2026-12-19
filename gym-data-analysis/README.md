# 🏋️ Gym Data Analysis — Exploratory Data Analysis

An Exploratory Data Analysis (EDA) project focused on understanding gym membership patterns, workout preferences, exercise frequency, and calorie expenditure using Python.

## 📌 Project Overview

This project explores a synthetic gym membership dataset containing **1,000 records and 13 original features**.

The goal is to clean, analyze, and visualize the data to discover patterns and relationships between different gym-related variables.

## 🛠️ Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Jupyter Notebook

## 📂 Project Structure

```text
gym-data-analysis/
│
├── data/
│   ├── gym_members.csv
│   └── gym_members_cleaned.csv
│
├── notebooks/
│   └── gym_eda.ipynb
│
├── visualizations/
│   ├── gender_distribution.png
│   ├── membership_distribution.png
│   ├── workout_distribution.png
│   ├── numerical_distributions.png
│   ├── correlation_heatmap.png
│   ├── workout_frequency_analysis.png
│   └── gender_workout_analysis.png
│
├── generate_data.py
└── README.md
```

## 🔍 Project Workflow

### 1. Dataset Understanding
- Explored dataset dimensions and structure.
- Inspected data types and statistical summaries.
- Identified missing values and duplicate records.

### 2. Data Cleaning
- Handled missing values using median imputation.
- Identified outliers using the IQR method.
- Recalculated BMI after weight imputation.
- Validated the cleaned dataset.

### 3. Univariate Analysis
- Analyzed categorical variables using count plots.
- Explored numerical distributions using histograms.
- Studied distributions using KDE plots.

### 4. Bivariate Analysis
- Workout duration vs. calories burned.
- Gender vs. workout type.
- Membership type vs. workout frequency.
- Age group vs. workout frequency.
- Weight vs. BMI.
- Correlation analysis.

### 5. Multivariate Analysis
- Workout type vs. membership type vs. calories burned.
- Workout frequency vs. calories burned vs. workout type.
- Gender vs. workout type vs. calories burned.

## 📊 Key Findings

1. Yoga has the highest member count, with 260 members.
2. Cardio has the highest average workout frequency at 3.57 sessions per week.
3. HIIT has the highest average calories burned at 383.18.
4. Workout duration and calories burned have a strong positive correlation of 0.819.
5. Weight and BMI have a strong positive correlation of 0.869.
6. Premium members have the highest average workout frequency at approximately 3.53 sessions per week.
7. Average calorie expenditure varies across workout types and gender groups.

## 📈 Visualizations

The project includes:
- Gender distribution
- Membership distribution
- Workout type distribution
- Numerical feature distributions
- Correlation heatmap
- Workout frequency bubble chart
- Gender-wise workout comparison

All generated plots are available in the `visualizations/` directory.

## ⚙️ How to Run

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
```

**2. Navigate to the project**

```bash
cd gym-data-analysis
```

**3. Install dependencies**

```bash
pip install numpy pandas matplotlib seaborn jupyter
```

**4. Generate the dataset**

```bash
python generate_data.py
```

**5. Open the notebook**

```bash
jupyter notebook notebooks/gym_eda.ipynb
```

## ⚠️ Limitations

- The dataset is synthetically generated and does not represent actual gym members.
- Correlation does not imply causation.
- Some relationships are influenced by the dataset generation process.
- Missing values were handled through median imputation.
- Outliers were identified but retained because they were not necessarily data errors.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Data cleaning and preprocessing.
- Exploratory data analysis using Pandas.
- Statistical summaries and correlation analysis.
- Data visualization using Matplotlib and Seaborn.
- Interpreting patterns and communicating analytical findings.

---

**Project Type:** Exploratory Data Analysis (EDA)  
**Status:** Completed  
**Language:** Python
