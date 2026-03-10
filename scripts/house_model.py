import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "house_model.pkl")
# Load the dataset
import pandas as pd

data = {
    "size": [500, 800, 1000, 1200, 1500],
    "price": [100000, 150000, 200000, 230000, 300000]
}

df = pd.DataFrame(data)

x = df[["size"]]
y = df["price"]

# Train a simple linear regression model

from sklearn.linear_model import LinearRegression

model = LinearRegression()

# Train the model on the data
model.fit(x, y)

# Make a prediction for a new house size
new_size = [[1100]]
predicted_price = model.predict(new_size)

print("Predicted price:", predicted_price)
print(f"Predicted price for a house of size {new_size[0][0]}: ${predicted_price[0]:.2f}")

# import joblib to save the model
import joblib


joblib.dump(model, MODEL_PATH)

print("Model trained and saved successfully.")


# Load the model and make a prediction
loaded_model = joblib.load(MODEL_PATH)
new_size1 = [[900]]
load_predicted_price = loaded_model.predict(new_size1)
print(f"Predicted price for a house of size {new_size1[0][0]}: ${load_predicted_price[0]:.2f}")