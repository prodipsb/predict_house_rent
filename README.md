# House Price Predictor AI

A simple AI microservice that predicts house prices based on the size of the house using **Linear Regression**.  
The model is trained in Python with **scikit-learn** and served via **FastAPI**.

---

## Project Structure


ai_learning/
│
├── ai-env/ # Python virtual environment
├── api/ # FastAPI service
│ └── ai_server.py
├── scripts/ # Training scripts
│ └── house_model.py
├── models/ # Saved trained models
│ └── house_model.pkl
├── data/ # (Optional) datasets
└── README.md # Project instructions


---

## Prerequisites

- Python 3.10+  
- pip  
- Virtual environment support  

> Optional: `curl` or browser to test API

---

## 1️⃣ Setup Project

Clone or copy the project folder:

```bash
git clone <your-repo-url>
cd ai_learning

Create and activate the virtual environment:

python3 -m venv ai-env
source ai-env/bin/activate

Install required packages:

pip install numpy pandas scikit-learn joblib fastapi uvicorn
2️⃣ Train the Model

Run the training script:

python scripts/house_model.py

You should see:

Predicted price for a house of size 1100: $216,000.00
Model saved at: /path/to/models/house_model.pkl

This generates the trained model at:

models/house_model.pkl
3️⃣ Run the API

Start the FastAPI server:

uvicorn api.ai_server:app --reload --port 9000

You should see:

Uvicorn running on http://127.0.0.1:9000
4️⃣ Test the API
Using Browser or Curl

Path Parameter (current setup):

http://127.0.0.1:9000/predict/1200

Expected response:

{
  "predicted_price": 230000
}

Optional: Query Parameter (if you change route)

http://127.0.0.1:9000/predict?size=1200
Using Swagger UI

FastAPI provides interactive docs:

http://127.0.0.1:9000/docs

You can test the /predict endpoint directly from the browser.