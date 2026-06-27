import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle

data = pd.read_csv("dataset/crop_data.csv")

soil_map = {
    "Loamy": 0,
    "Sandy": 1,
    "Clay": 2
}

data["soil"] = data["soil"].map(soil_map)

X = data[["soil", "rainfall", "temperature"]]
y = data["crop"]

model = DecisionTreeClassifier()

model.fit(X, y)

pickle.dump(model, open("crop_model.pkl", "wb"))

print("AI Model Created Successfully")