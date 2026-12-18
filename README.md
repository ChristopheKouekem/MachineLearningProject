# Project Guide

## 1. Download the dataset
The dataset is not included. Download CEAS_08.csv and put it in this folder.

* https://github.com/rokibulroni/Phishing-Email-Dataset/blob/main/CEAS_08.csv
* It is also part of the Kaggle "Phishing Email Dataset": https://www.kaggle.com/datasets/naserabdullahalam/phishing-email-dataset

## 2. Install the packages

pip install -r requirements.txt


## 3. Run the labs in order
Run the notebooks one after another, because each one uses the results of the one before:

1. 01_data_preprocessing.ipynb
2. 02_feature_engineering_eda.ipynb
3. 03_clustering.ipynb
4. 04_models.ipynb
5. 05_privacy.ipynb
6. 06_threat_forecasting.ipynb

## 4. Start the dashboard

streamlit run app.py

The dashboard opens in the browser.
