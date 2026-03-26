from fastapi import FastAPI

from source.predict import predict

app= FastAPI()


@app.get("/")
def home():
    return('API is Running you will get the results shortly')

@app.post("/predict")
def get_prediction(area:float, bedrooms:int):
    result= predict(area, bedrooms)
    return result


