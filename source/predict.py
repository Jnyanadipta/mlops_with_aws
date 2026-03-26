import joblib
import numpy as np
import pandas as pd

def load_model():
    model = joblib.load('model/model.pkl')
    return model


def predict (area, bedrooms):
    model= load_model()
    features= np.array([[area, bedrooms]])
    predict= model.predict(features)

    return float(predict[0])

