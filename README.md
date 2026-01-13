# Automated Calling Bell 🔔

A simple Python project that plays a bell sound automatically detecting your face.
Go and use it on your doorbell !

## Features
- Plays DoorBell.mp3 on command
- Simple and lightweight
- Easy to run
- faster, using frame-skip and lower hight-width

## Requirements
- Python 3.8+
- pygame
- opencv-python
- face-recognition
- numpy (downgraded version than 2)

## File Structure
Automated-Calling-Bell/
├── DoorBell.mp3
├── README.md

## installments
Use the 'pip install' command for all.
But, you have to install cmake and dlib before installing face-recognition.
Search in google 'cp311 dlib wheel download'
then download using the github website.
then in terminal/powershell type and run 'pip install {file path of that cp311-dlib.whl file}'.
Then install face-recognition!

## Warnings 
When you will use anything to play sound inside the webcam, don't try it modularly, use manually.
Avoid using the player.py !
Must use numpy downgraded version (Here used 1.26.4)

## Author 
Rahatur Riyad,
Backend and AI (pyhton),
Bangladesh.
