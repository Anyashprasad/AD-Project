# House Price Prediction Portal

## Project Description
This web application predicts house prices using machine learning. The system uses the Boston Housing dataset and a Random Forest regression model to estimate property values based on various features.

## Features
- Interactive web interface for inputting property details
- Real-time price prediction using trained ML model
- Detailed input/output display
- Responsive design for desktop and mobile

## Installation

### Prerequisites
- Python 3.7+
- pip package manager

### Setup Instructions

1. **Clone the repository** (or download the project files):
   ```bash
   git clone https://github.com/yourusername/house-price-prediction.git
   cd house-price-prediction
   ```

2. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Access the web interface**:
   Open your browser and navigate to: `http://localhost:5000`

## Usage

1. **Input Property Details**:
   - Fill in all 13 feature values in the form
   - Each field has a description to help understand what value to enter
   - All fields are required

2. **Get Prediction**:
   - Click "Predict House Price" button
   - View the predicted price and your input details

3. **Make Another Prediction**:
   - Click "Make Another Prediction" to start over

## Project Structure

```
house_price_prediction/
├── app.py                  # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   ├── index.html         # Main input form
│   └── result.html        # Prediction results page
├── house_price_model.pkl  # Trained model (auto-generated)
├── README.md              # This file
└── PLAN.md                # Implementation plan
```

## Model Information

- **Dataset**: Boston Housing Dataset
- **Algorithm**: Random Forest Regressor
- **Features**: 13 property attributes
- **Target**: Median value of owner-occupied homes (in $1000s)
- **Performance Metrics**:
  - MAE (Mean Absolute Error)
  - RMSE (Root Mean Squared Error)
  - R2 Score

## Input Features Description

| Feature | Description | Typical Range |
|---------|-------------|---------------|
| CRIM | Per capita crime rate by town | 0.0 - 90.0 |
| ZN | Proportion of residential land zoned for large lots | 0.0 - 100.0 |
| INDUS | Proportion of non-retail business acres | 0.0 - 50.0 |
| CHAS | Charles River dummy variable (1 if tract bounds river; 0 otherwise) | 0 or 1 |
| NOX | Nitric oxides concentration (parts per 10 million) | 0.3 - 0.9 |
| RM | Average number of rooms per dwelling | 3.0 - 9.0 |
| AGE | Proportion of owner-occupied units built prior to 1940 | 0.0 - 100.0 |
| DIS | Weighted distances to employment centers | 1.0 - 12.0 |
| RAD | Index of accessibility to radial highways | 1.0 - 24.0 |
| TAX | Full-value property-tax rate per $10,000 | 187.0 - 711.0 |
| PTRATIO | Pupil-teacher ratio by town | 12.0 - 22.0 |
| B | 1000(Bk - 0.63)^2 where Bk is proportion of blacks | 0.0 - 400.0 |
| LSTAT | % lower status of the population | 1.0 - 40.0 |

## Sample Input Values

For testing, you can use these sample values that represent a typical Boston suburb:
- CRIM: 0.25
- ZN: 12.5
- INDUS: 7.87
- CHAS: 0
- NOX: 0.524
- RM: 6.123
- AGE: 65.2
- DIS: 4.09
- RAD: 4
- TAX: 307
- PTRATIO: 15.3
- B: 396.9
- LSTAT: 10.98

## Technical Details

- **Framework**: Flask 2.3.3
- **Machine Learning**: scikit-learn 1.3.0
- **Frontend**: HTML5, CSS3
- **Model Persistence**: joblib

## Limitations

- This is an educational project using historical data
- Predictions are based on the Boston Housing dataset from 1978
- Real-world prices may differ significantly
- Not suitable for actual property valuation

## Future Enhancements

- Add more datasets for different cities
- Implement model comparison feature
- Add visualization of feature importance
- Include historical price trends
- Add user authentication for saving predictions

## License

This project is for educational purposes only as part of the Application Development Laboratory course.

## Contact

For questions about this project, please contact:
- Course Instructor: [Instructor Name]
- Project Group: [Your Group Name]
