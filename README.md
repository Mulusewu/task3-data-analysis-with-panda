# 🚢 Titanic Data Analysis & Custom Dataset Engineering

**Data Science Bootcamp: Task 3 – Exploratory Data Analysis (EDA) with Pandas**

## 📌 Project Overview

This project demonstrates advanced data manipulation using the **Pandas** library. It is divided into two phases:

1. **Custom Dataset Construction:** Engineering a developer-centric dataset from dictionary structures.
2. **Titanic Survival Analysis:** Performing deep-dive EDA on the historical Titanic dataset to uncover survival patterns based on demographics and socio-economic status.

---

## 🛠️ Implementation Details

### Part 1: Custom Developer Metrics

- **Structure:** 15 rows × 5 columns.
- **Features:** Developer Name, Primary Language, Hours Logged, PRs Merged, and Bugs Fixed.
- **Indexing:** Implemented custom alphanumeric indexing (e.g., `Dev_01`) for non-sequential data retrieval.

### Part 2: Titanic EDA Workflow

[Image of data cleaning process flowchart]

#### 1. Data Cleaning (Imputation Logic)

- **Age:** Missing values were filled using the **Median** to ensure the distribution remains robust against outliers.
- **Embarked:** Missing values were filled using the **Mode** (most frequent port).
- **Cabin:** This feature was dropped due to high sparsity (>70% missing data), which would have introduced noise into the analysis.

#### 2. Feature Engineering

- **Age Grouping:** Created a categorical `AgeGroup` column (Child, Teen, Adult, Senior) using `pd.cut()` to analyze survival rates across life stages.

---

## 📊 Key Insights & Findings

Based on the analysis, the following survival trends were identified:

| Metric               | Observation                                                                                                    |
| :------------------- | :------------------------------------------------------------------------------------------------------------- |
| **Gender**           | Females had a survival rate of ~74%, compared to ~18% for males.                                               |
| **Class**            | 1st Class passengers were prioritized, showing significantly higher survival probabilities than 3rd Class.     |
| **Age**              | Children (Age < 12) were prioritized across all classes, showing higher survival rates than the average adult. |
| **Optimal Survival** | The highest probability of survival was found in **1st Class Female** passengers.                              |

---

## 🚀 How to Run the Analysis

1. **Activate Environment:**
   ```bash
   conda activate astu_ds
   ```
