from netmiko import ConnectHandler
class AristaSwitchDriver:
    """Handles SSH connection and CLI commands to an Arista switch."""

    def __init__(self, switch_ip, username, password):
        self.device = {
            "device_type": "arista_eos",
            "host": switch_ip,
            "username": username,
            "password": password,
        }

        self.connection = None

    def connect(self):
        """Establish SSH connection to the switch."""

        print(f"Connecting to switch {self.device['host']}...")

        self.connection = ConnectHandler(**self.device)

        self.connection.enable()

        print("Connected successfully.")

    def disconnect(self):
        """Close the SSH connection."""

        if self.connection:
            self.connection.disconnect()
            print("Disconnected from switch.")

    def provision_vlan(
        self,
        vlan_id: int,
        vlan_name: str,
        gateway_ip: str,
        ports: list[str],
    ) -> bool:
        """Create VLAN and allow it on the requested ports."""

        print(f"Provisioning VLAN {vlan_id}...")
        try:
            commands = [
                f"vlan {vlan_id}",
                f"name {vlan_name}",
                "exit",
                f"interface Vlan{vlan_id}",
                f"ip address {gateway_ip}",
                "no shutdown",
                "exit",
            ]

            for port in ports:
                commands.extend([
                    f"interface {port}",
                    "switchport mode trunk",
                    f"switchport trunk allowed vlan add {vlan_id}",
                    "exit",
                ])

            output = self.connection.send_config_set(commands)
            print(output)
            return True
        except Exception as e:
            print("unable to configure the switch,error occured")
            print(f'error: - {e}')
            return False
        finally:
            # dicsonnect the switch
            self.disconnect()
            
    def release_vlan(
        self,
        vlan_id: int,
        ports: list[str],
    ):
        """Remove VLAN from ports and delete the VLAN."""

        print(f"Releasing VLAN {vlan_id}...")
        try:
            commands = []

            for port in ports:
                commands.extend([
                    f"interface {port}",
                    f"switchport trunk allowed vlan remove {vlan_id}",
                    "exit",
                ])

            commands.append(f"no vlan {vlan_id}")

            output = self.connection.send_config_set(commands)

            return output

        except Exception as e:
            
            print("unable to configure the switch,error occured")
            print(f'error: - {e}')
            return False
        finally:
            # dicsonnect the switch
            self.disconnect()