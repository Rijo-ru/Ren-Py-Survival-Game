# game/options.rpy

init -1 python:
    # Основные настройки проекта
    build.name = "LastThreshold"
    build.directory_name = "LastThreshold"
    build.executable_name = "LastThreshold"
    
    # Информация о версии
    config.version = "1.0"
    
    # Настройки окна
    gui.init(1920, 1080)

define config.name = _("Последний Рубеж")
define config.version = "1.0"
define gui.show_name = True

# Настройки экрана
define config.screen_width = 1920
define config.screen_height = 1080

# Настройки звука
define config.has_sound = True
define config.has_music = True
define config.has_voice = False

# Настройки сохранений
define config.save_directory = "LastThreshold-17012345"
define config.rollback_enabled = False  # Отключаем откат для сложных игр

# Производительность
define config.gl2 = True
define config.framerate = 60