# Vlan-Manual-Configsteps
Manual VLAN Creation &amp; Python-Based VLAN Automation for Network Provisioning

enable
configure terminal
vlan 100
   name cluster_1234_VLAN100
   exit
interface Vlan100
   ip address 192.168.1.1/24
   no shutdown
   exit
interface Ethernet1
   switchport mode trunk
   switchport trunk allowed vlan add 100
   exit

interface Ethernet2
   switchport mode trunk
   switchport trunk allowed vlan add 100
   exit
write memory
enable
configure terminal
 interface Ethernet1
   switchport trunk allowed vlan remove 100
   exit

interface Ethernet2
   switchport trunk allowed vlan remove 100
   exit
no vlan 100



Python-Based VLAN Automation for Network Provisioning :

from netmiko import ConnectHandler

# --- 1. The Core Network Driver ---
class AristaSwitchDriver:
    """This class handles the actual SSH connection and CLI commands to the switch."""

    def __init__(self, switch_ip, username, password):
        # Define the device connection details
        self.device = {
            'device_type': 'arista_eos',  # Use 'cisco_ios' if deploying on Cisco
            'host': switch_ip,
            'username': username,
            'password': password,
        }
        self.connection = None

    def connect(self):
        """Establish SSH connection to the switch."""
        print(f"Connecting to switch {self.device['host']}...")
        self.connection = ConnectHandler(**self.device)
        self.connection.enable()  # Elevates privileges (runs 'enable')

    def disconnect(self):
        """Close the SSH connection safely."""
        if self.connection:
            self.connection.disconnect()
            print(f"Disconnected from {self.device['host']}.")

    def provision_vlan(self, vlan_id: int, vlan_name: str, gateway_ip: str, ports: list):
        """Executes CLI commands to create a VLAN and tag ports."""
        print(f"Provisioning VLAN {vlan_id} on switch...")

        commands = [
            f"vlan {vlan_id}",
            f"name {vlan_name}",
            "exit",
            f"interface Vlan{vlan_id}",
            f"ip address {gateway_ip}",
            "no shutdown",
            "exit"
        ]

        # Add trunking and vlan tagging for each port
        for port in ports:
            commands.extend([
                f"interface {port}",
                "switchport mode trunk",
                f"switchport trunk allowed vlan add {vlan_id}",
                "exit"
            ])

        # Send configuration commands
        output = self.connection.send_config_set(commands)
        # Save configuration
        self.connection.send_command("write memory")
        return output

    def release_vlan(self, vlan_id: int, ports: list):
        """Executes CLI commands to untag ports and delete the VLAN."""
        print(f"Releasing VLAN {vlan_id} from switch...")

        commands = []

        # Remove VLAN from all trunk ports first
        for port in ports:
            commands.extend([
                f"interface {port}",
                f"switchport trunk allowed vlan remove {vlan_id}",
                "exit"
            ])

        # Delete the VLAN globally
        commands.append(f"no vlan {vlan_id}")

        # Send configuration commands
        output = self.connection.send_config_set(commands)
        # Save configuration
        self.connection.send_command("write memory")
        return output

# --- 2. The Configuration Manager ---
class SwitchConfig:
    """This class reads your API data and manages the switch driver."""

    @staticmethod
    def configure_vlan(data: dict):
        # Initialize the driver with credentials from the data dictionary
        driver = AristaSwitchDriver(
            switch_ip=data.get('switch_ip'),
            username=data.get('username'),
            password=data.get('password')
        )

        # We use try/finally to ensure we ALWAYS disconnect, even if an error occurs
        try:
            driver.connect()
            output = driver.provision_vlan(
                vlan_id=data.get('vlan_id'),
                vlan_name=data.get('vlan_name'),
                gateway_ip=data.get('gateway_ip'),
                ports=data.get('ports', [])
            )
            print("VLAN successfully configured!")
            return output
        except Exception as e:
            print(f"Failed to configure VLAN: {str(e)}")
            raise e
        finally:
            driver.disconnect()

    @staticmethod
    def release_vlan(data: dict):
        # Initialize the driver with credentials from the data dictionary
        driver = AristaSwitchDriver(
            switch_ip=data.get('switch_ip'),
            username=data.get('username'),
            password=data.get('password')
        )

        try:
            driver.connect()
            output = driver.release_vlan(
                vlan_id=data.get('vlan_id'),
                ports=data.get('ports', [])
            )
            print("VLAN successfully released!")
            return output
        except Exception as e:
            print(f"Failed to release VLAN: {str(e)}")
            raise e
        finally:
            driver.disconnect()
