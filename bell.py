import cv2
import face_recognition as fs
from pygame import mixer
import time
from screeninfo import get_monitors

mixer.init()
mixer.music.load('DoorBell.mp3')

cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 360)

monitor = get_monitors()[0]
sc_width = monitor.width
sc_height = monitor.height

cap_width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
cap_height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)

X_pos = int((sc_width - cap_width) / 2)
Y_pos = int((sc_height - cap_height) / 2)

played = False
count = 0

cv2.namedWindow('Calling Bell')
cv2.moveWindow('Calling Bell', X_pos, Y_pos)
while True:
    ret, frame = cap.read()
    if not ret:
        break

    count += 1
    if count % 3 == 0:
        rgb_frame = frame[:, :, ::-1]
        face_locations = fs.face_locations(rgb_frame,model='hog')
        
        if face_locations and not played:
            mixer.music.play()
            while mixer.music.get_busy():
                time.sleep(0.1)
            played = True
        elif not face_locations:
            played = False
        else:
            pass
    cv2.imshow('Calling Bell', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()