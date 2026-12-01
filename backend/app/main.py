from fastapi import FastAPI

app = FastAPI(
    title="College Community Automation",
    description="Automated email reminders for inactive Discord Community members.",
    version="1.0.0"
)

@app.get("/")

def home():
    return {
        "message": "College Community Automation API is running!"
    }

@app.get("/health")
def health_check():
    return{
        "status":"healthy"
    }