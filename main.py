
from fastapi import FastAPI
import uvicorn
from api.routers.dynamic_vlan.router import dynamic_vlan_router

# Initialize the FastAPI App
app = FastAPI(title="Dynamic VLAN Automation API", version="1.0")

# Register your dynamic_vlan router
# This means all endpoints in router.py will automatically start with /dynamic_vlan
app.include_router(dynamic_vlan_router)

@app.get("/")
def root():
    return {"message": "Welcome to the Dynamic VLAN Automation API. Go to /docs to test endpoints."}

if __name__ == "__main__":
    # Start the server with auto-reload
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
