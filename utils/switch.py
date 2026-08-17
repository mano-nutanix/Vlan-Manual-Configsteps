from netmiko import ConnectHandler


class SwitchConfig:

    @staticmethod
    def configure_vlan(data: dict):
        """
        Configure a VLAN on the Arista switch.
        """

        switch_ip = data.get("switch_ip")
        username = data.get("username")
        password = data.get("password")

        vlan_id = data.get("vlan_id")
        vlan_name = data.get("vlan_name")
        ports = data.get("tagged_ports", [])

        device = {
            "device_type": "arista_eos",
            "host": switch_ip,
            "username": username,
            "password": password,
        }

        connection = None

        try:
            print(f"--> Connecting to switch {switch_ip}")

            connection = ConnectHandler(**device)
            connection.enable()

            print(f"--> Creating VLAN {vlan_id}")

            commands = [
                f"vlan {vlan_id}",
                f"name {vlan_name}",
                "exit"
            ]

            # Configure the required ports
            for port in ports:
                commands.extend([
                    f"interface {port}",
                    "switchport mode trunk",
                    f"switchport trunk allowed vlan add {vlan_id}",
                    "exit"
                ])

            output = connection.send_config_set(commands)

            # Save configuration
            connection.send_command("write memory")

            return {
                "success": True,
                "operation": "configure_vlan",
                "vlan_id": vlan_id,
                "vlan_name": vlan_name,
                "ports": ports,
                "switch_output": output
            }

        except Exception as e:

            return {
                "success": False,
                "operation": "configure_vlan",
                "error": str(e)
            }

        finally:

            if connection:
                connection.disconnect()
                print("--> Disconnected from switch")

    @staticmethod
    def release_vlan(data: dict):
        """
        Remove VLAN from the Arista switch.
        """

        switch_ip = data.get("switch_ip")
        username = data.get("username")
        password = data.get("password")

        vlan_id = data.get("vlan_id")
        ports = data.get("tagged_ports", [])

        device = {
            "device_type": "arista_eos",
            "host": switch_ip,
            "username": username,
            "password": password,
        }

        connection = None

        try:
            print(f"--> Connecting to switch {switch_ip}")

            connection = ConnectHandler(**device)
            connection.enable()

            print(f"--> Releasing VLAN {vlan_id}")

            commands = []

            # Remove VLAN from the ports
            for port in ports:
                commands.extend([
                    f"interface {port}",
                    f"switchport trunk allowed vlan remove {vlan_id}",
                    "exit"
                ])

            # Delete VLAN
            commands.append(f"no vlan {vlan_id}")

            output = connection.send_config_set(commands)

            # Save configuration
            connection.send_command("write memory")

            return {
                "success": True,
                "operation": "release_vlan",
                "vlan_id": vlan_id,
                "ports": ports,
                "switch_output": output
            }

        except Exception as e:

            return {
                "success": False,
                "operation": "release_vlan",
                "error": str(e)
            }

        finally:

            if connection:
                connection.disconnect()
                print("--> Disconnected from switch")