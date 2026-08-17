from utils.switch import SwitchConfig as Switch
class DynamicVLANService:
    """Core logic for automating the switch."""
    @staticmethod
    def reserve(request):
            
            print(f"--> Provisioning VLANs for cluster: {request.get('cluster_name')}")
            reserve=Switch.reserve_vlan(request)
            return request  # Simulating VLAN provisioning logic
    @staticmethod
    def release(request):
            vlan_ids=request.get('vlan_ids')
            print(f"--> Releasing VLAN IDs: {vlan_ids} for cluster: {request.get('cluster_name')}")
            # Simulating VLAN teardown logic
            reserve=Switch.release_vlan(request)

            return {
                "released_vlans": vlan_ids,
                "untagged_ports": ["Ethernet1", "Ethernet2"],
                "message": "VLANs successfully deleted from switch."
            }
    
