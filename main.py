import speech_recognition as sr
from jarvice_mechanism import jarvice_start, jarvice_main_func, jarvice_triggered
from jarvice_commands import jarvice_exit_triggers, jarvice_open_triggers

print("Очікую команд... Скажіть 'Джарвіс' і вашу команду.")

while True:
    try:
        jarvice_voice_text = jarvice_start()
    except sr.UnknownValueError:
        continue       
    except sr.RequestError:
        continue
    
    if jarvice_triggered(jarvice_open_triggers, jarvice_voice_text):
        print(f"Вітаю сер! Я до ваших послуг")
        break
    else:
        continue
jarvice_main_func(jarvice_exit_triggers)