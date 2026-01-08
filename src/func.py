import os
import time

import pyautogui as py
import win32com.client


def press(tecla, qtd):
    for i in range(qtd):
        py.PAUSE = 0.5
        py.press(tecla)


def hotkey(tecla1, tecla2, qtd):
    for i in range(qtd):
        py.PAUSE = 0.5
        py.hotkey(tecla1, tecla2)
