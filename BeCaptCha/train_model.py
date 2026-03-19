import numpy as np
import json
import os
from model import extract_features
from sklearn.ensemble import RandomForestClassifier
import pickle

# onde ficam os dados
DATA_DIR = "data"

def load_dataset():
    X = []
    y = []

    for label in ["human", "bot"]:
        folder = os.path.join(DATA_DIR, label)
        for fname in os.listdir(folder):
            path = os.path.join(folder, fname)

            with open(path, "r") as f:
                data = json.load(f)

            touch = data["touch"]
            accel = data["accel"]

            features = extract_features(touch, accel)

            X.append(features)
            y.append(0 if label == "human" else 1)

    return np.array(X), np.array(y)


def train():
    print("Carregando dataset...")
    X, y = load_dataset()
    print("Dataset carregado!", X.shape)

    print("Treinando modelo...")
    clf = RandomForestClassifier(n_estimators=300)
    clf.fit(X, y)

    print("Salvando modelo...")
    with open("modelo.pkl", "wb") as f:
        pickle.dump(clf, f)

    print("Modelo treinado e salvo!")

if __name__ == "__main__":
    train()