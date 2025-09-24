#!/usr/bin/env python3
# build.py

import os
import shutil
import zipfile
from datetime import datetime

class GameBuilder:
    def __init__(self):
        self.project_dir = os.path.dirname(os.path.abspath(__file__))
        self.game_dir = os.path.join(self.project_dir, 'game')
        self.build_dir = os.path.join(self.project_dir, 'build')
        
    def clean_build(self):
        """Очистка предыдущих сборок"""
        if os.path.exists(self.build_dir):
            shutil.rmtree(self.build_dir)
        os.makedirs(self.build_dir)
        
    def validate_files(self):
        """Проверка необходимых файлов"""
        required_files = [
            'script.rpy',
            'screens.rpy', 
            'gui.rpy',
            'options.rpy'
        ]
        
        for file in required_files:
            if not os.path.exists(os.path.join(self.game_dir, file)):
                raise FileNotFoundError(f"Не найден файл: {file}")
                
    def create_distribution(self):
        """Создание дистрибутива"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        dist_name = f"LastThreshold_{timestamp}"
        dist_path = os.path.join(self.build_dir, dist_name)
        
        # Копируем папку game
        shutil.copytree(self.game_dir, dist_path)
        
        # Создаем README для дистрибутива
        with open(os.path.join(dist_path, 'README.txt'), 'w', encoding='utf-8') as f:
            f.write("Последний Рубеж - игра на движке Ren'Py\n")
            f.write("Для запуска поместите папку в директорию games/ вашей установки Ren'Py\n")
        
        # Архивируем
        with zipfile.ZipFile(f"{dist_path}.zip", 'w') as zipf:
            for root, dirs, files in os.walk(dist_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, self.build_dir)
                    zipf.write(file_path, arcname)
        
        print(f"Сборка создана: {dist_path}.zip")
        
    def build(self):
        """Основной процесс сборки"""
        print("Начало сборки...")
        
        try:
            self.clean_build()
            self.validate_files()
            self.create_distribution()
            print("Сборка завершена успешно!")
            
        except Exception as e:
            print(f"Ошибка сборки: {e}")

if __name__ == "__main__":
    builder = GameBuilder()
    builder.build()