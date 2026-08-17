from pydantic import BaseModel
from ipaddress import IPv4Address, IPv4Network
from pydantic import BaseModel, Field, field_validator
class ReserveRequest(BaseModel):
    vlan_id: int
    vlan_name: str
    gateway_ip: str
    ports: list[str]


class ReleaseRequest(BaseModel):
    vlan_id: int = Field(..., ge=1, le=4094)
    tagged_ports: list[str] = []
    