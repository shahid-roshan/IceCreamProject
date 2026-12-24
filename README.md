# Ice Cream Sales Revenue Prediction

A Machine Learning web application that predicts ice cream sales revenue based on temperature using Linear Regression.

## Project Overview

Ice Cream Sales Revenue Prediction is a Machine Learning project developed to estimate ice cream sales revenue using temperature as the input feature.

The project follows a complete Machine Learning workflow, from dataset selection and exploratory data analysis to preprocessing, model training, evaluation, and visualization.

A FastAPI backend serves predictions through an API, while an Angular frontend provides a user interface for entering temperature and viewing the predicted revenue.

## Project Objectives

• Understand the relationship between temperature and ice cream sales revenue.

• Prepare and analyze the dataset.

• Build a Linear Regression model.

• Evaluate model performance using standard regression metrics.

• Understand underfitting, overfitting, best fit, and generalization.

• Integrate the trained model with a web application.

## Main Features

• Temperature based revenue prediction.

• Data cleaning and preprocessing.

• Exploratory Data Analysis.

• Linear Regression model training.

• Model evaluation using MAE, RMSE, and R².

• Training and testing performance comparison.

• Data and model visualization.

• FastAPI prediction endpoint.

• Angular based frontend interface.

## Technologies Used

| Area | Technology |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit learn |
| Data Analysis | Pandas |
| Model Saving | Joblib |
| Visualization | Matplotlib |
| Backend | FastAPI |
| API Server | Uvicorn |
| Frontend | Angular |
| Language | TypeScript |
| Data Format | CSV |

## Dataset Information

Dataset: Ice Cream Sales Dataset

Source: Kaggle

https://www.kaggle.com/datasets/sakshisatre/ice-cream-sales-dataset

The dataset contains two columns:

| Column | Description |
|---|---|
| Temperature | Input feature (X) |
| Revenue | Target variable (Y) |

Original dataset: 500 records

Cleaned dataset: 497 records

Duplicate records removed: 3

Missing values after preprocessing: 0

## Machine Learning Workflow

The project follows these steps:

1. Dataset Selection
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. Train Test Split
5. Model Training
6. Model Evaluation
7. Underfitting, Overfitting, and Best Fit Analysis
8. Generalization
9. Visualization

## Model Information

Algorithm: Linear Regression

Learning Type: Supervised Learning

Input Feature: Temperature

Target Variable: Revenue

The model learns the relationship between temperature and revenue from the training data and uses that relationship to predict revenue for new temperature values.

## Model Evaluation

The model is evaluated using:

**MAE (Mean Absolute Error)**

Measures the average absolute difference between actual and predicted values.

**RMSE (Root Mean Squared Error)**

Measures prediction error while giving more weight to larger errors.

**R² Score**

Measures how well the model explains variation in the target variable.

Training and testing scores are also compared to understand model fit and generalization.

## Underfitting, Overfitting, and Best Fit

**Underfitting:** The model does not learn the data pattern properly and performs poorly on both training and testing data.

**Overfitting:** The model performs very well on training data but performs noticeably worse on testing data.

**Best Fit:** The model performs well on both training and testing data, with a relatively small performance gap.

## Project Structure

```text
IceCreamProject/
│
├── backend/
│   ├── dataset/
│   │   ├── Ice Cream.csv
│   │   └── cleaned_icecream.csv
│   │
│   ├── ml_pipeline/
│   │   ├── 02_eda.py
│   │   ├── 03_preprocessing.py
│   │   ├── 04_train_test_split.py
│   │   ├── 05_train.py
│   │   ├── 06_evaluation.py
│   │   ├── 07_underfit_overfit_bestfit.py
│   │   ├── 08_generalization.py
│   │   ├── 09_visualization.py
│   │   └── dataset_info.txt
│   │
│   ├── model/
│   │   └── icecream_model.pkl
│   │
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── app/
│   │   ├── main.ts
│   │   └── styles.css
│   ├── angular.json
│   └── package.json
│
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shahid-roshan/IceCreamProject.git
cd IceCreamProject
```

### 2. Setup Backend

Install Python dependencies:

```bash
pip install -r backend/requirements.txt
```

Run the FastAPI server from the project root:

```bash
python -m uvicorn backend.main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### 3. Setup Frontend

Open another terminal:

```bash
cd frontend
npm install
npx ng serve
```

Open the local frontend address shown in the terminal, usually:

http://localhost:4200

## API Information

Prediction Endpoint:

`POST /predict`

Request Body:

```json
{
  "temperature": 30
}
```

The API returns the input temperature and the predicted revenue.

## Project Status

The Machine Learning model, FastAPI backend, and Angular frontend have been implemented and connected.

## Future Improvements

• Add more relevant input features.

• Improve model evaluation and comparison.

• Add more visual analytics.

• Improve input validation and error handling.

• Explore additional regression algorithms.

## Author

**Shahid Roshan**

GitHub: https://github.com/shahid-roshan

## License

This project is developed for educational and learning purposes.
