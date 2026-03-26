import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_percentage_error, mean_squared_error
import os
import pickle

## Create folder
data = os.makedirs('data', exist_ok=True)
model = os.makedirs('model', exist_ok=True)


## sample data
data = pd.DataFrame({'area':[700, 750, 800, 900], 'bed rooms':[2,2,2,3], 'price':[50, 55, 60, 68]})

## Save data
data.to_csv('data/data.csv', index=False)

# sepearting dependent , independent features
x = data.drop('price', axis=1)
y = data['price']

# train model
model = LinearRegression()
model.fit(x,y)

# save the model
import joblib
joblib.dump(model, 'model/model.pkl')

print('model created , trained and saved')