import speech_recognition as sr
from search_apps_mechanism import launch_via_start

recognizer = sr.Recognizer()

def jarvice_start():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)
    voice_text = recognizer.recognize_google(audio, language="uk-UA").lower()
    return voice_text

def jarvice_triggered(open_triggers:list,voice_text:list )->bool:
    for word in open_triggers:
        if word in voice_text:
            return True
    return False

def jarvice_main_func(exit_triggers:list):
    while True:
      try: 
        with sr.Microphone() as source:
          audio_command = recognizer.listen(source)
        command_text = recognizer.recognize_google(audio_command, language="uk-UA").lower()
        print(f"Розпізнано: \"{command_text}\"")
      except sr.UnknownValueError:
        print("Не розчуто. Повторіть, будь ласка...")
        continue
      except sr.RequestError:
        print("Помилка сервісу розпізнавання. Перевірте інтернет-з'єднання.")
        continue

      if "відкрий" in command_text:
        app_name_ua = command_text.replace("відкрий", "").strip().lower()
        
        print(f"> Відкриваю {app_name_ua.capitalize()}...")
        launch_via_start(app_name_ua)
        continue
                
      for word in exit_triggers:
        if word in command_text:
          print("Бувайте, сер!")
          return