from fastapi import FastAPI

app = FastAPI(
    title="Worklog by Jith",
    description="Personal career and engineering worklog API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {"message": "Worklog API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}