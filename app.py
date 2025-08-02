from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import joblib

app = Flask(__name__)

# Load the trained model and encoders
model = joblib.load('model.pkl')
encoders = joblib.load('encoders.pkl')
le_car = encoders['car']
le_fuel = encoders['fuel']
le_trans = encoders['trans']

# Features used in training
features = ['car_name_encoded', 'car_age', 'driven_kms', 'fuel_type', 'transmission', 'owner']

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    error_message = None

    if request.method == 'POST':
        try:
            car_name = request.form['car_name'].lower()
            car_age = int(request.form['car_age'])
            driven_kms = int(request.form['driven_kms'])
            fuel_type = request.form['fuel_type'].capitalize()
            transmission = request.form['transmission'].capitalize()
            owner = int(request.form['owner'])

            # Validate car name
            if car_name not in le_car.classes_:
                error_message = f"Car name '{car_name}' not in training data."
            else:
                car_encoded = le_car.transform([car_name])[0]
                fuel_encoded = le_fuel.transform([fuel_type])[0]
                trans_encoded = le_trans.transform([transmission])[0]

                input_df = pd.DataFrame([[
                    car_encoded, car_age, driven_kms, fuel_encoded, trans_encoded, owner
                ]], columns=features)

                predicted_price = model.predict(input_df)[0]
                prediction = round(predicted_price, 2)

        except Exception as e:
            error_message = str(e)

    return render_template('index.html', prediction=prediction, error_message=error_message)

if __name__ == '__main__':
    app.run(debug=True)
