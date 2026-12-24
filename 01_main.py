from fastapi import FastAPI 

'''
uvicorn file_name:object_name --reload
'''

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the HOME page !!"}

@app.get("/about")
def about():
    return {"message": "Hey I'm Rudra a BCA 3rd year student and my aim is to enjoy this life"}

@app.get("/skills")
def skills():
    return {"message": "My skills revolve around Python and it's Data libraries like [Numpy , Pandas , Matplotlib , Seaborn] and currently learning it's backend framework FastAPI."}

@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "version": app.version,
        "service": "personal-api-playground"
    }