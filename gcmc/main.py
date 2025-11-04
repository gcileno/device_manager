'''
Executável do sistema GCMC.
'''
from time import sleep
from device_manager.manager import DeviceManager
from utils.cli import home, list_available_devices, get_device_serial, clear_screen

if __name__ == "__main__":

    manager = DeviceManager()
    devices = manager.connector.visible_devices()

    device_action = None

    while True:

        task = home()

        if task == "L":           
            list_available_devices(devices)
            input("Pressione Enter para continuar...")
        
        elif task == "C":

            serial = get_device_serial(devices)

            manager.connect_devices(serial)

            if manager.is_connected(serial):
                print(f"Conectado ao device: {manager}")
                device_action = manager.get_device_actions(serial)

                print("Desbloqueando tela do device...")
                device_action.unlock_screen()
                sleep(2)

                print("Abrindo a câmera do device...")
                device_action.camera.open()
                sleep(3)

                print("Tirando uma foto...")
                device_action.camera.take_picture()

                print("Salvando a foto em maquina local...")
                sleep(2)
                device_action.pull_file(remote_path="/sdcard/DCIM/Camera", local_path="gcmc/pictures/")

                print("Limpar fotos do device...")
                #device_action.remove_file(remote_path="/sdcard/DCIM/Camera")
                device_action.camera.clear_pictures()
                sleep(5)

                print("Fechando a câmera do device...")
                device_action.home_button()


            else:
                print("Falha ao conectar ao device.")
            
            input("Pressione Enter para continuar voltar para home...")
        
        elif task == "X":
            clear_screen()
            print("Saindo do Gerenciador de Devices.")
            exit()
