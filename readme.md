# 🛒 Online Shopper Purchase Prediction

## 📌 Project Overview
This project predicts whether an online shopping session will result in a **purchase** (`Revenue = True`) or **no purchase** (`Revenue = False`) using the **Online Shoppers Purchasing Intention Dataset**.

The project demonstrates a **complete end-to-end machine learning pipeline**, including:
- Database normalization (3NF)
- Exploratory Data Analysis (EDA)
- Multiple machine learning experiments
- Model selection using F1-score
- Model deployment using FastAPI
- User interface with Streamlit
- Containerization using Docker

---

## 🎯 Problem Statement
**Task:** Binary Classification  
**Objective:** Predict whether an online shopping session will result in a purchase  
**Target Variable:** `Revenue`

| Value | Meaning |
|-----|--------|
| 1 | Purchase |
| 0 | No Purchase |

---

---

## 🗄️ Database Design (3NF)
The dataset was normalized into **Third Normal Form (3NF)** to remove redundancy and ensure data integrity.

### Tables:
- **Dimension Tables**
  - Month
  - VisitorType
  - Browser
  - Region
  - TrafficType
  - OperatingSystems
- **Fact Table**
  - Session-level behavioral data

---

## 📊 Exploratory Data Analysis (EDA)
Key observations:
- Dataset is **imbalanced** (~15% positive purchase sessions)
- Many numerical features are **right-skewed**
- Strong predictors include:
  - `PageValues`
  - `ProductRelated` 
  - `ExitRates` 
  - `BounceRate` 
  - `Specialday`
  - `weekend`
- Stratified train-test split was required to preserve class distribution

---

## 🤖 Machine Learning Experiments
Seven experiments were conducted and tracked using **MLflow**.

| Experiment | Description |
|----------|-------------|
| Exp1 | Baseline Logistic Regression |
| Exp2 | Multiple Models (LogReg, Ridge, RF) |
| Exp3 | Feature Engineering |
| Exp4 | Feature Selection |
| Exp5 | PCA |
| Exp6 | Threshold Tuning |
| Exp7 | Calibration + Threshold Tuning |

**Primary Evaluation Metric:** F1-score (chosen due to class imbalance)

---

## 🏆 Best Model Selection
The final model was selected based on **highest test F1-score** and stable cross-validation performance.

| Model | Test F1 |
|------|--------|
| **Logistic Regression (Final Model)** | **0.6445** |
| Calibration + Threshold | 0.6380 |
| Other Experiments | < 0.62 |

✅ **Final Model:** Logistic Regression Pipeline  
✅ **Test F1-score:** **0.6445**





