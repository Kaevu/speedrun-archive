from fastapi import FastAPI

app = FastAPI(title="Chess Archive Api")

@app.get("/")
def root():
    return {"message":"Hello"}
