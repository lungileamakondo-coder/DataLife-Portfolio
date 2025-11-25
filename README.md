📊 DataLife Portfolio
End-to-End Data Engineering, Data Science, GIS, Machine Learning & Cloud Deployment

This repository contains a complete, production-ready data science portfolio built using large real-world datasets (US Accidents & South African Crime Stats).
It covers every stage of a modern data project, including ingestion, cleaning, EDA, GIS mapping, machine learning, deployment, and cloud hosting.

🚀 Project Structure
01_data_ingestion/
    universal_ingestion/
        ingest.py
        ingestion_pipeline.ipynb
        data/
            raw/       <-- raw CSVs
            clean/     <-- cleaned Parquet outputs
        schemas/       <-- auto-generated JSON schemas

02_eda_analysis/
    us_accidents_eda.ipynb
    sa_crime_eda.ipynb

03_gis_analysis/
    mapping_hotspots.ipynb

04_feature_engineering/
    accident_features.ipynb

05_ml_model/
    severity_prediction.ipynb

06_model_api/
    fastapi_app.py

07_streamlit_dashboard/
    dashboard.py

08_cloud_deployment/
    deployment_notes.md

🧱 1. Data Ingestion & Cleaning Pipeline
✔ Fully automated universal CSV pipeline
✔ Generates:

Cleaned Parquet files

JSON schema

JSON data profile

Standardised column types

Validated data structure

✔ Tools:

pandas, pyarrow, json, pathlib

🔍 2. Exploratory Data Analysis (EDA)

Performed on:

US Accidents Dataset (7M+ rows)

SA Crime Statistics Dataset

Includes:

Missing value analysis

Time-of-day patterns

Weekend/weekday trends

Correlations

Feature distributions

Outliers

Accident severity distribution

Visuals: matplotlib, seaborn, plotly

🗺 3. GIS & Spatial Analysis

Using:

geopandas

contextily

kepler.gl

folium

Includes:

Accident hotspot maps

Spatial clustering (DBSCAN/HDBSCAN)

Province-level crime choropleths

Station-boundary overlays

Risk area identification

🤖 4. Machine Learning Model

Target:
🎯 Predict accident severity using geospatial, temporal, and road environment features

Models:

Logistic Regression

RandomForest

XGBoost

LightGBM

Neural Networks (optional)

Includes:

Train/val/test splits

Hyperparameter tuning

Model explainability

Feature importance

ROC AUC analysis

🔌 5. Model Deployment (FastAPI)

A production-ready API exposing:

/predict → returns severity class

/health → system check

/info → model metadata

🖥 6. Streamlit Dashboard

Interactive dashboard containing:

EDA overview

GIS maps

Severity predictor

Upload-your-own-data functionality

☁ 7. Cloud Deployment

Deployment options supported:

Streamlit Cloud

Render

HuggingFace Spaces

Google Cloud Run

AWS EC2 (optional)

Architecture:

User → Streamlit → FastAPI Model API → ML Model → Response

🧠 Tech Stack

Languages: Python
Libraries: Pandas, NumPy, Matplotlib, Seaborn, GeoPandas, FastAPI, PyTorch/XGBoost
Cloud: Streamlit Cloud, Render, GCP
Tools: Git, GitHub, Conda, VS Code, Jupyter Lab

📬 Contact

Name: LA Makondo
Skills: Data Science, Weather Forecasting, GIS, Remote Sensing, Machine Learning
LinkedIn: https://www.linkedin.com/in/makondo-lungile-5b89b6208/
Email: lungilea.makondo@gmail.com

🎉 Final Notes

This portfolio demonstrates a complete end-to-end data pipeline suitable for:

Data Scientist

Data Engineer

GIS Analyst

Remote Sensing Analyst

Machine Learning Engineer

MLOps Engineer

Cloud App Developer
