import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    SWITCH_IP:str = os.environ.get("SWITCH_IP")
    SWITCH_USER:str =os.environ.get("SWITCH_USER")
    SWITCH_PASS:str =os.environ.get("SWITCH_PASS")