House Price Prediction ML Deployment Project
Project Overview
This project is an end-to-end Machine Learning deployment application developed using Python, FastAPI, and Scikit-Learn.

## The project predicts house prices based on different housing features such as:

area
bedrooms
bathrooms
stories
parking
furnishing status
The trained Machine Learning model is deployed using FastAPI with JWT authentication and SQLite database integration.

## Technologies Used

Python
FastAPI
Scikit-Learn
Pandas
SQLite3
JWT Authentication
Pickle
Postman

## Features

House price prediction using DecisionTreeRegressor
User registration and login
JWT token authentication
Protected prediction API
SQLite database integration
API request logging
Standard API response structure
Machine Learning Workflow
Load housing dataset
Preprocess categorical data using Label Encoding
Split dataset into train and test data
Train DecisionTreeRegressor model
Evaluate model using:
MAE
MSE
R² Score
Save trained model using Pickle
Saved Model:
housing_model.pkl

## API Endpoints

Register User
POST /register

Login User
POST /login

Predict House Price
POST /predict

Protected using JWT Authentication.

Run Project
Install dependencies:

pip install -r requirements.txt
Run application:

python app.py
Swagger Docs:

http://127.0.0.1:8000/docs

## Conclusion

This project demonstrates the complete workflow of:

Machine Learning model training
Model deployment using FastAPI
Authentication handling
Database integration
API testing and prediction workflow
