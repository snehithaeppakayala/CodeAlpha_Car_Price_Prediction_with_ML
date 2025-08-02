#  Car Price Prediction using Machine Learning (Flask Web App)

This project predicts the **selling price of used cars** using a machine learning model built with **Random Forest Regressor**, visualized using **Seaborn and Matplotlib**, and deployed through a **Flask web application**.

---

##  Features

- Real-time car price prediction
- Input parameters:
  - Car Name
  - Car Age
  - Kilometers Driven
  - Fuel Type
  - Transmission
  - Number of Owners
- Encodes categorical variables with LabelEncoder
- Includes interactive visualizations for analysis
- Responsive and styled frontend using HTML & CSS

---

##  Tech Stack

- **Python**
- **Pandas**, **NumPy**
- **scikit-learn** for machine learning
- **Seaborn**, **Matplotlib** for visualization
- **Flask** for web framework
- **HTML + CSS** for frontend UI
- **joblib** for model serialization

---

##  Project Structure

car-price-predictor/
├── app.py # Flask backend
├── model.pkl # Trained ML model
├── encoders.pkl # Label encoders for car/fuel/transmission
├── car data.csv # Dataset
├── requirements.txt # Python dependencies
├── templates/
│ └── index.html # Web form template
└── README.md # Project documentation

##  Visualizations

-  Average Selling Price by Fuel Type (Bar Plot)
![alt text](<Screenshot 2025-08-02 221855.png>)

-  Fuel Type Distribution (Pie Chart)
![alt text](<Screenshot 2025-08-02 221926.png>)

-  Transmission vs Price (Bar Plot)
![alt text](<Screenshot 2025-08-02 222001.png>)

-  Car Age vs Average Selling Price (Line Plot)
![alt text](<Screenshot 2025-08-02 222028.png>)

-  Kms Driven vs Average Price (Line Plot by Bins)
![alt text](<Screenshot 2025-08-02 222054.png>)


##  Model Evaluation

| Metric        | Score (example)|
|---------------|----------------|
| MAE           | 0.80           |
| MSE           | 1.62           |
| RMSE          | 1.27           |
| R² Score      | 0.93           |

---

##  How to Run the App Locally

###  Clone the Repository
git clone https://github.com/snehithaeppakayala/CodeAlpha_Car_Price_prediction_with_ML.git
cd CodeAlpha_Car_Price_prediction_with_ML


### Install Dependencies
pip install -r requirements.txt
### Run Flask App
python app.py
Visit: http://127.0.0.1:5000 in your browser.

 Dataset Description
car_name: Name/brand of the car

year: Year of manufacturing

selling_price: Target variable (in ₹)

driven_kms: Kilometers driven

fuel_type: Petrol, Diesel, CNG

transmission: Manual or Automatic

owner: Number of previous owners