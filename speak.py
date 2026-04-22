# speak.py
import pygame
from gtts import gTTS
import os
lang_code = "en"
def set_lang(code):
    global lang_code
    lang_code = code
def speak(text):
    tts = gTTS(text,lang=lang_code)
    tts.save('hello.mp3')
    pygame.mixer.init()
    pygame.mixer.music.load('hello.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    pygame.mixer.music.unload()
    os.remove('hello.mp3')