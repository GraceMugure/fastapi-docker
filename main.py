from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "FastAPI + Docker demo working!"}

@app.post("/predict")
def predict(number: int):
    result = "even" if number % 2 == 0 else "odd"
    return {"number": number, "result": result}
