from fastapi import FastAPI
from app.routers import vulns, auth
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="VulnTracker API",
    version="1.0.0.0",
    description="Backend to track vulnerabilities for practice",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow React
    allow_credentials=True,
    allow_methods=["*"],   # allows OPTIONS
    allow_headers=["*"],
)




app.include_router(vulns.router, prefix="/vulnerabilities", tags=["Vulnerabilities"])
app.include_router(auth.router, prefix="/auth", tags=["Auth"])

@app.get("/")
def read_root():
    return {"message": "VulnTracker API is running"}