import pyautogui
import time
import os

# Pausa entre os comandos para permitir a execução
pyautogui.PAUSE = 1

# Abre a barra de pesquisa do sistema (simula pressionar a tecla Super/Windows)
pyautogui.hotkey('win')

# Tempo de espera para a barra de pesquisa abrir
time.sleep(1)

# Digita "anydesk" na barra de pesquisa
pyautogui.write('anydesk')

# Pressiona Enter para abrir o AnyDesk
pyautogui.press('enter')

# Tempo de espera para o AnyDesk abrir
time.sleep(5)

# Diretório onde a captura de tela será armazenada
screenshot_dir = "/home/pi/screenshots"

# Cria o diretório, se não existir
if not os.path.exists(screenshot_dir):
    os.makedirs(screenshot_dir)

# Nome do arquivo de captura de tela com timestamp
screenshot_path = os.path.join(screenshot_dir, f"screenshot_{int(time.time())}.png")

# Tira a captura de tela
pyautogui.screenshot(screenshot_path)

# Exibe uma mensagem de confirmação
print(f"Captura de tela salva em: {screenshot_path}")

