import time
import keyboard
import pyperclip

def launch_via_start(app_name: str, delay_open=0.4, delay_type=0.3):
    """
    Відкриває пошук 'Пуск', вставляє назву додатка та запускає його.
    Використовує буфер обміну (Ctrl+V), щоби обійти розкладку клавіатури.
    """
    keyboard.send('esc')
    time.sleep(0.1)

    keyboard.send('windows+s')
    time.sleep(delay_open)

    pyperclip.copy(app_name)
    keyboard.send('ctrl+v')
    time.sleep(delay_type)

    keyboard.send('enter')
