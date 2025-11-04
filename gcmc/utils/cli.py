'''
CLI -  Comando em Linha de Inteface
Boas vindas ao usuario
lista de devices disponíveis
entrada de usuario com IP do device
'''

import os
from time import sleep


def home():
    clear_screen()

    opcs = ("L", "C", "X")
    print("=====================================")
    print("  Bem vindo ao Gerenciador de Devices  ")
    print("=====================================")
    print("L. Lista de devices disponíveis:")
    print("C. Conecte device.")
    print("X. Sair.")
    print("=====================================")
    _imput = input(f"\nDigite o numero da tarefa: ").upper()

    if _imput not in opcs:
        print("Opção inválida. Tente novamente.")
        return home()
    
    return _imput

def list_available_devices(devices):
    clear_screen()
    print("========================================")
    print("   Dispositivos Disponíveis   ")
    print("========================================")
    for idx, device in enumerate(devices, start=1):
        print(f"{idx}. SERIAL: {device.serial_number} - IP: {device.ip}")
    print("========================================")

def get_device_serial(devices):

    list_available_devices(devices)
    serial = input("insira o Serial do device que deseja conectar: ")

    for device in devices:
        if serial == device.serial_number:
            return serial
    else:
        print("Dispositivo não encontrado. Tente novamente.")
        sleep(2)
        return get_device_serial(devices)

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")