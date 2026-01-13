from pygame import mixer
import time

def play(x):
    mixer.init()
    mixer.music.load(x)
    mixer.music.play()

    while mixer.music.get_busy():
        time.sleep(1)