import os
import asyncio
from fastapi import FastAPI, WebSocket
from cloudlink import server
from cloudlink.protocols import cl4

# 1. Initialize FastAPI for Render's HTTP health checks
app = FastAPI()

# 2. Initialize CloudLink 4 Server
cl_server = server()
cl_server.logging_level = 2 # Log connections and commands
cl_server.load_protocol(cl4) # Enforce CloudLink 4 protocol layout

@app.get("/")
def health_check():
    """Keeps the Render deployment active."""
    return {"status": "CloudLink 4 Server is online"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """Accepts incoming CloudLink client traffic."""
    await websocket.accept()
    # Cast FastAPI connection directly into CloudLink's internal handler
    await cl_server.connection_handler(websocket)

if __name__ == "__main__":
    import uvicorn
    # Pull dynamic port assignment enforced by Render (defaults to 10000)
    port = int(os.environ.get("PORT", 10000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)
