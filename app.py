# House Price Prediction Portal
from flask import Flask, render_template, request
import numpy as np
import pandas as pd
from sklearn.datasets import fetch_openml
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import os

app = Flask(__name__)

# Load or train model
MODEL_PATH = 'house_price_model.pkl'

def load_or_train_model():
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
    else:
        # Load Boston Housing dataset from original source
        data_url = "http://lib.stat.cmu.edu/datasets/boston"
        raw_df = pd.read_csv(data_url, sep=r"\s+", skiprows=22, header=None)
        data = np.hstack([raw_df.values[::2, :], raw_df.values[1::2, :2]])
        target = raw_df.values[1::2, 2]
        
        X = pd.DataFrame(data, columns=['CRIM', 'ZN', 'INDUS', 'CHAS', 'NOX', 'RM', 'AGE', 
                                       'DIS', 'RAD', 'TAX', 'PTRATIO', 'B', 'LSTAT'])
        y = target
        
        # Train-test split
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train model
        model = RandomForestRegressor(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = model.predict(X_test)
        print(f"Model trained - MAE: {mean_absolute_error(y_test, y_pred):.2f}")
        print(f"RMSE: {np.sqrt(mean_squared_error(y_test, y_pred)):.2f}")
        print(f"R2 Score: {r2_score(y_test, y_pred):.2f}")
        
        # Save model
        joblib.dump(model, MODEL_PATH)
    
    return model

# Load model at startup
model = load_or_train_model()
feature_names = ['CRIM', 'ZN', 'INDUS', 'CHAS', 'NOX', 'RM', 'AGE', 
                  'DIS', 'RAD', 'TAX', 'PTRATIO', 'B', 'LSTAT']

@app.route('/')
def home():
    return render_template('index.html', features=feature_names)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get input values from form
        input_data = [float(request.form.get(f, 0)) for f in feature_names]
        
        # Convert to numpy array and reshape for prediction
        input_array = np.array(input_data).reshape(1, -1)
        
        # Make prediction
        prediction = model.predict(input_array)[0]
        
        return render_template('result.html', 
                             prediction=f"${prediction*1000:,.2f}",
                             features=feature_names,
                             inputs=input_data)
    except Exception as e:
        return str(e)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
