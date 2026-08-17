from pydantic import BaseModel
class DynamicVLANService(BaseModel):
    vlan_id: int
    vlan_name: str
    cidr: str
    netmask: str
    gateway_ip: str
    dhcp_start_ip: str
    dhcp_end_ip: str
    static_start_ip: str
    static_end_ip: str
    is_routable: bool
    tagged_ports: list[str]

from ipaddress import IPv4Address, IPv4Network
from pydantic import BaseModel, Field, field_validator


class ReserveRequest(BaseModel):
    vlan_id: int = Field(..., ge=1, le=4094)
    vlan_name: str = Field(..., min_length=1, max_length=64)

    cidr: str
    netmask: str
    gateway_ip: str

    dhcp_start_ip: str
    dhcp_end_ip: str

    static_start_ip: str
    static_end_ip: str

    is_routable: bool = True

    tagged_ports: list[str] = []

    @field_validator("cidr")
    @classmethod
    def validate_cidr(cls, value):
        IPv4Network(value, strict=False)
        return value

    @field_validator(
        "gateway_ip",
        "dhcp_start_ip",
        "dhcp_end_ip",
        "static_start_ip",
        "static_end_ip",
    )
    @classmethod
    def validate_ip(cls, value):
        IPv4Address(value)
        return value


class ReleaseRequest(BaseModel):
    vlan_id: int = Field(..., ge=1, le=4094)
    tagged_ports: list[str] = []
    