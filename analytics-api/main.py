import os

import uvicorn
from fastapi import FastAPI
from routes import router

app = FastAPI(title="Border Alerts Analytics API")
app.include_router(router)

if __name__ == "__main__":
    uvicorn.run(
        'main:app',
        host=os.getenv('SERVER_HOST', '0.0.0.0'),
        port=os.getenv('SERVER_PORT', 8000),
        reload=os.getenv('DEBUG', False),
    )
