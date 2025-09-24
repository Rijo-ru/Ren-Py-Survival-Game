# game/screens.rpy

screen stats_overlay():
    zorder 100
    frame:
        xalign 0.02
        yalign 0.02
        background Frame("gui/overlay.png", 12, 12)
        xpadding 25
        ypadding 20
        
        vbox:
            spacing 5
            text "День: [persistent.day_count]" style "survival_text" size 22
            null height 10
            
            # Здоровье
            hbox:
                spacing 10
                text "❤" color "#ff4444" size 24
                bar:
                    value player_stats['health']
                    range 100
                    xmaximum 200
                    left_gutter 0
                    right_gutter 0
                    thumb None
                    left_bar Frame("gui/bar/health_full.png", 12, 12)
                    right_bar Frame("gui/bar/health_empty.png", 12, 12)
                text "[player_stats['health']]/100" style "survival_text" size 20
            
            # Сытость
            hbox:
                spacing 10
                text "🍖" size 24
                bar:
                    value player_stats['hunger']
                    range 100
                    xmaximum 200
                    thumb None
                    left_bar Frame("gui/bar/hunger_full.png", 12, 12)
                    right_bar Frame("gui/bar/hunger_empty.png", 12, 12)
                text "[player_stats['hunger']]/100" style "survival_text" size 20
            
            # Жажда
            hbox:
                spacing 10
                text "💧" size 24
                bar:
                    value player_stats['thirst']
                    range 100
                    xmaximum 200
                    thumb None
                    left_bar Frame("gui/bar/thirst_full.png", 12, 12)
                    right_bar Frame("gui/bar/thirst_empty.png", 12, 12)
                text "[player_stats['thirst']]/100" style "survival_text" size 20
            
            # Мораль
            hbox:
                spacing 10
                text "😊" size 24
                bar:
                    value player_stats['morale']
                    range 100
                    xmaximum 200
                    thumb None
                    left_bar Frame("gui/bar/morale_full.png", 12, 12)
                    right_bar Frame("gui/bar/morale_empty.png", 12, 12)
                text "[player_stats['morale']]/100" style "survival_text" size 20

screen day_action_menu():
    modal True
    zorder 200
    
    # Затемнение фона
    add Solid("#00000080")
    
    frame:
        xalign 0.5
        yalign 0.5
        background Frame("gui/frame.png", 24, 24)
        xpadding 50
        ypadding 40
        xmaximum 600
        
        vbox:
            spacing 20
            text "Выберите действие:" xalign 0.5 style "survival_text" size 28
            
            # Основные действия
            if player_stats['fatigue'] < 80 and player_stats['health'] > 20:
                vbox:
                    spacing 10
                    textbutton "Исследовать соседние квартиры":
                        action Jump("explore_apartments")
                        style "survival_button"
                        xfill True
                    
                    textbutton "Отправиться в супермаркет":
                        action Jump("explore_supermarket") 
                        style "survival_button"
                        xfill True
                    
                    textbutton "Проверить аптеку":
                        action Jump("explore_pharmacy")
                        style "survival_button"
                        xfill True
            
            # Восстановительные действия
            vbox:
                spacing 10
                textbutton "Отдохнуть в укрытии":
                    action Jump("rest_action")
                    style "survival_button"
                    xfill True
                
                if player_stats['fatigue'] >= 50:
                    textbutton "Поспать (восстановить силы)":
                        action Jump("sleep_action")
                        style "survival_button"
                        xfill True
            
            # Сервисные кнопки
            hbox:
                spacing 10
                xalign 0.5
                textbutton "Инвентарь":
                    action Show("inventory_screen")
                    style "small_button"
                
                textbutton "Сохранить":
                    action ShowMenu("save")
                    style "small_button"
                
                textbutton "Настройки":
                    action ShowMenu("preferences")
                    style "small_button"

init python:
    # Стили для кнопок
    style.survival_button = Style(style.button)
    style.survival_button.background = Frame("gui/button/idle.png", 12, 12)
    style.survival_button.hover_background = Frame("gui/button/hover.png", 12, 12)
    style.survival_button.xminimum = 300
    style.survival_button.ypadding = 15
    
    style.small_button = Style(style.button)
    style.small_button.background = Frame("gui/button/small_idle.png", 8, 8)
    style.small_button.hover_background = Frame("gui/button/small_hover.png", 8, 8)
    style.small_button.xminimum = 120