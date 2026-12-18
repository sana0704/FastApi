from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    print("its working")
    return("hey i am fastapi")