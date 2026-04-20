import pandas as pd
from sklearn.linear_model import LinearRegression

def train_model():
    data = pd.read_csv("data/traffic.csv")

    X = data[["users", "priority"]]
    y = data["bandwidth"]

    model = LinearRegression()
    model.fit(X, y)

    return model

def predict_bandwidth(model, users, priority):
    return model.predict([[users, priority]])[0]