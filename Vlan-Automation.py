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
    ):
        """Create VLAN and allow it on the requested ports."""

        print(f"Provisioning VLAN {vlan_id}...")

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

        return output

    def release_vlan(
        self,
        vlan_id: int,
        ports: list[str],
    ):
        """Remove VLAN from ports and delete the VLAN."""

        print(f"Releasing VLAN {vlan_id}...")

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


class SwitchConfig:
    """Connects the service layer to the Arista switch driver."""

    @staticmethod
    def configure_vlan(data: dict):

        driver = AristaSwitchDriver(
            switch_ip=data.get("switch_ip"),
            username=data.get("username"),
            password=data.get("password"),
        )

        try:
            driver.connect()

            output = driver.provision_vlan(
                vlan_id=data.get("vlan_id"),
                vlan_name=data.get("vlan_name"),
                gateway_ip=data.get("gateway_ip"),
                ports=data.get("tagged_ports", []),
            )

            return {
                "status": "SUCCESS",
                "message": "VLAN configuration sent to switch.",
                "output": output,
            }

        except Exception as e:

            return {
                "status": "FAILED",
                "message": str(e),
            }

        finally:
            driver.disconnect()

    @staticmethod
    def release_vlan(data: dict):

        driver = AristaSwitchDriver(
            switch_ip=data.get("switch_ip"),
            username=data.get("username"),
            password=data.get("password"),
        )

        try:
            driver.connect()

            output = driver.release_vlan(
                vlan_id=data.get("vlan_id"),
                ports=data.get("tagged_ports", []),
            )

            return {
                "status": "SUCCESS",
                "message": "VLAN release commands sent to switch.",
                "output": output,
            }

        except Exception as e:

            return {
                "status": "FAILED",
                "message": str(e),
            }

        finally:
            driver.disconnect()