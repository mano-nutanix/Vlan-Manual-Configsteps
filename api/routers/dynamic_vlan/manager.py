from utils.switch import AristaSwitchDriver
from config.config import Config
from fastapi import status
class DynamicVLANService:
    """Core logic for automating the switch."""
    # Loading the default configuration from env file
    switch_ip:str = Config.SWITCH_IP
    username:str = Config.SWITCH_USER
    password:str = Config.SWITCH_PASS
            #End
    @staticmethod
    def reserve(request:dict) -> dict:
        """This function create the new vlans

        Args:
            request (dict): required parameeters,like vlan id,name,ports

        Returns:
            dict: api response
        """
        
        
        # Connect and reserve the vlan
        load_switch=AristaSwitchDriver(DynamicVLANService.switch_ip,DynamicVLANService.username,DynamicVLANService.password)# Load the switch config
        connect = load_switch.connect() # connecting the switch
        create_vlan:bool=load_switch.provision_vlan(request)# create the vlan
        # End
        
        if create_vlan:
            return {"message":"success fully created the vlan","is_success":True,"status_code":status.HTTP_200_OK}
        else:
            
            return {"message":"unable to create the vlan","is_success":False,"status_code":status.HTTP_500_INTERNAL_SERVER_ERROR}
    @staticmethod
    def release(request:dict) -> dict:
        """This function delete the created vlans
        
            Args:
                request (dict): required parameeters,like vlan id,name,ports
        
            Returns:
                dict: api response
        """
        # Connect and reserve the vlan
        load_switch=AristaSwitchDriver(DynamicVLANService.switch_ip,DynamicVLANService.username,DynamicVLANService.password)# Load the switch config
        connect = load_switch.connect() # connecting the switch
        create_vlan:bool=load_switch.release_vlan(request)# delete the vlan
        
        if create_vlan:
            return {"message":"success fully deleted the vlan","is_success":True,"status_code":status.HTTP_200_OK}
        else:
            return {"message":"unable to delete the vlan","is_success":False,"status_code":status.HTTP_500_INTERNAL_SERVER_ERROR}