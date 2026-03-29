from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.process import router
import uvicorn

app = FastAPI(title="Speech-to-Speech API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/")
async def root():
    return {"message": "Speech-to-Speech Translation API is running!"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)