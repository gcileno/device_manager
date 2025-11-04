"""
Implementação do gerenciador de device usando o device manager.
"""

from device_manager import DeviceManager


manager = DeviceManager()

disponiveis = manager.connector.visible_devices()

for device in disponiveis:
    print(f"Dispositivo encontrado: {device}")
