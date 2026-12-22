# Sales Demand Forecasting Dashboard

## Project Overview

The Sales Demand Forecasting Dashboard is a machine learning-based web application that predicts future product sales using historical sales data.

The system uses machine learning algorithms to forecast demand for different stores and products. It provides interactive visualizations, sales insights, filtering options, and downloadable forecast reports.

## Objectives

- Analyze historical sales data.
- Predict future product demand.
- Compare machine learning models.
- Visualize sales forecasts through an interactive dashboard.
- Identify top-performing stores and products.
- Generate downloadable forecast reports.

## Technologies Used

**Programming Language**
- Python

**Machine Learning and Data Analysis**
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- LightGBM

**Visualization**
- Matplotlib
- Seaborn
- Chart.js

**Web Development**
- Flask
- HTML
- CSS
- Bootstrap
- JavaScript


## Dataset

**Dataset:** Store Item Demand Forecasting Dataset

**Source:** Kaggle – Demand Forecasting Kernels Only

https://www.kaggle.com/competitions/demand-forecasting-kernels-only/data

Dataset details:
- 913,000 records
- 10 stores
- 50 products
- Historical period: January 2013 – December 2017
- Features: Date, Store, Item and Sales

## Machine Learning Models

Two machine learning algorithms were trained and evaluated:

1. XGBoost Regressor
2. LightGBM Regressor

### Model Performance

| Metric | XGBoost | LightGBM |
|---|---:|---:|
| MAE | 6.1065 | 6.1031 |
| RMSE | 7.9353 | 7.9271 |
| WAPE | 10.38% | 10.38% |

**Selected Model:** LightGBM

LightGBM achieved slightly better validation performance and was selected for forecasting.

## Key Features

1. Historical sales data analysis.
2. Machine learning-based sales prediction.
3. 7-day, 30-day and 90-day forecasting.
4. Interactive sales forecasting dashboard.
5. Store-wise sales analysis.
6. Product-wise demand analysis.
7. Actual vs Forecast comparison visualization.
8. Forecast Insights:
   - Highest sales month
   - Top-performing store
   - Highest-demand product
   - Sales change percentage
9. Interactive store and product filters.
10. Downloadable filtered CSV forecast reports.

## Project Structure

```text
Sales_Demand_Forecasting/
│
├── dataset/
│   ├── train.csv
│   └── processed/
│       └── processed_data.csv
│
├── models/
│   ├── forecasting_model.pkl
│   └── model_comparison.csv
│
├── src/
│   ├── eda.py
│   ├── feature_engineering.py
│   ├── train_model.py
│   ├── predict.py
│   └── visualize_forecast.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── dashboard.js
│
├── outputs/
│   ├── sales_forecast.csv
│   └── charts/
│
├── app.py
├── requirements.txt
└── README.md
```

## Installation and Execution

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to Project Folder

```bash
cd Sales_Demand_Forecasting
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Flask Application

```bash
python app.py
```

### 5. Open the Dashboard

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## Forecasting Results

The trained LightGBM model generates forecasts for the next 90 days.

The forecast period in the current dataset run is:

- Start Date: 01 January 2018
- End Date: 31 March 2018
- Forecast Records: 45,000

The dashboard allows users to explore predicted sales using interactive filters and visualizations.

## Screenshot
<img width="1366" height="604" alt="image" src="https://github.com/user-attachments/assets/3f9fe825-c44a-445c-b9d1-d3b2711c5ccc" />
<img width="1366" height="445" alt="image" src="https://github.com/user-attachments/assets/12e9456f-5a96-4e52-8320-af4e1a269689" />
<img width="1366" height="626" alt="image" src="https://github.com/user-attachments/assets/642c2203-acc6-4d62-bd84-a962b2258c2b" />
<img width="1366" height="537" alt="image" src="https://github.com/user-attachments/assets/86cfbfac-5b76-437f-982c-4a105a7bfce3" />


## Future Scope

- Integrate real-time sales data.
- Add automated model retraining.
- Deploy the application on a cloud platform.
- Add advanced forecasting algorithms.
- Improve forecasting performance with additional business features.

## Conclusion

The Sales Demand Forecasting Dashboard demonstrates how machine learning can be used to analyze historical sales patterns and forecast future product demand.

It provides an interactive platform for exploring sales trends, understanding demand patterns and supporting data-driven business decisions.

---

**Project Domain:** Artificial Intelligence and Data Science  
**Project Type:** Machine Learning and Web Application
