from models.dyanamic_vlan_service import ReserveRequest
from fastapi import APIRouter
from .manager import DynamicVLANService as Manager
dynamic_vlan_router = APIRouter(prefix="/dynamic_vlan", tags=["Dynamic VLAN Service"])

class DynamicVLANManager:
    
    @dynamic_vlan_router.post("/reserve")
    def reserve_vlan(request: ReserveRequest):
        """API Endpoint to Reserve a VLAN"""

        # Call the core service
        data = Manager.reserve(request.model_dump())
        return {"status": "SUCCESS", "data": data}

    @dynamic_vlan_router.post("/release")
    def release_vlan(request: ReserveRequest):
        """API Endpoint to Release a VLAN"""
        data = Manager.release(request.model_dump())
        return {"status": "SUCCESS", "data": data}
