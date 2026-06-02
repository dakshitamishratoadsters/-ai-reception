from fastapi import FastAPI
from dotenv import load_dotenv

from app.api.v1.voice import router as voice_router

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Hotel Receptionist AI"
)

# Register Voice Routes
app.include_router(
    voice_router,
    tags=["Voice"]
)

@app.get("/")
async def root():
    return {
        "message": "Hotel Receptionist AI Running"
    }