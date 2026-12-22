from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.authentication._user import _User


app = FastAPI(title="track-money", version="0.1.0")

@app.get("/health")
async def health_check():
    user = _User(name='Test User', email='teste@teste.com', password='testpassword')
    return JSONResponse({"status": user.hashed_password})




if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)