# game/gui.rpy

init -1 python:
    # Цвета интерфейса
    gui.accent_color = '#c80000'
    gui.idle_color = '#606060'
    gui.hover_color = '#ffffff'
    
    # Размеры текста
    gui.text_size = 28
    gui.name_text_size = 36
    gui.interface_text_size = 24
    
    # Настройки окон
    gui.textbox_height = 250

init python:
    # Кастомные стили для игры выживания
    style.survival_text = Style(style.default)
    style.survival_text.size = 24
    style.survival_text.color = "#ffffff"
    style.survival_text.outlines = [(2, "#000000", 0, 0)]
    
    style.danger_text = Style(style.survival_text)
    style.danger_text.color = "#ff4444"